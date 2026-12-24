"""Fit PS2 action menus and align the intermission and save-data fields."""
import json
import struct
from pathlib import Path

import keystone
from fix_ps2_library import file_offset
from insert_text import encode
from ps2_translation_native import extend, sha

ROOT = Path(__file__).resolve().parents[1]
DRAW = 0x130610
MEASURE = 0x1319c0
ASCII_DRAW = 0x130d78
ASCII_MEASURE = 0x131a88
COUNTER_VTABLE = 0x488980
POPUP_S1 = (0x166e88, 0x1671c0, 0x167870)
POPUP_S0 = (0x168ea8, 0x1691b0)
UPGRADE_WIDTHS = (0x166edc, 0x167214, 0x168eec)
INTERMISSION_NUMBERS = (0x14ddd8, 0x14de20, 0x14de60,
                        0x14e5ac, 0x14e5f4, 0x14e63c, 0x14e678)


def patch(source):
    meta = json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text())
    _, offset, va, _, size, *_ = struct.unpack_from('<8I', source, 148)
    assert offset + size == len(source)
    meta.update(segment_offset=hex(offset), segment_va=hex(va), segment_bytes=size,
                target_sha256=sha(source))
    start = (va + size + 15) & ~15
    payload = bytearray(encode('Unit Upgrade'))
    payload.extend(bytes(-len(payload) % 16))
    ks = keystone.Ks(keystone.KS_ARCH_MIPS,
                     keystone.KS_MODE_MIPS64 | keystone.KS_MODE_LITTLE_ENDIAN)
    changes, hooks = [], {}

    def code(asm):
        address = start + len(payload)
        payload.extend(bytes(ks.asm('.set noreorder\n.option pic0\n' + asm, address)[0]))
        return address

    # Each wrapper receives the real font context and uses the same integer
    # advance as the renderer. Preserve every draw argument across measurement.
    def aligned(prefix, measure, draw, center=False, trim=False):
        trimming = '''
        trim:
            lbu $24,0($a1)
            addiu $25,$zero,0x20
            beq $24,$25,ascii_space
            nop
            addiu $25,$zero,0x81
            bne $24,$25,trimmed
            nop
            lbu $24,1($a1)
            addiu $25,$zero,0x40
            bne $24,$25,trimmed
            nop
            b trim
            addiu $a1,$a1,2
        ascii_space:
            b trim
            addiu $a1,$a1,1
        trimmed:
        ''' if trim else ''
        return code(prefix + f'''
            addiu $sp,$sp,-48
            sd $ra,40($sp)
            sd $a0,0($sp)
            sw $a2,16($sp)
            sw $a3,20($sp)
            sw $8,24($sp)
            {trimming}
            sd $a1,8($sp)
            jal {measure}
            nop
            ld $a0,0($sp)
            ld $a1,8($sp)
            lw $a2,16($sp)
            lw $a3,20($sp)
            lw $8,24($sp)
            {'srl $v0,$v0,1' if center else ''}
            subu $a2,$a2,$v0
            ld $ra,40($sp)
            j {draw}
            addiu $sp,$sp,48
        bypass:
            j {draw}
            nop
        ''')

    def popup(owner, width, guard=False):
        check = f'''
            lw $24,0x24({owner})
            lui $25,0x48
            ori $25,$25,0x8980
            bne $24,$25,bypass
            nop
        ''' if guard else ''
        return aligned(check + f'''
            lw $a2,0x9c({owner})
            lw $24,{width}({owner})
            srl $24,$24,1
            addu $a2,$a2,$24
        ''', MEASURE, DRAW, center=True)

    popup1 = popup('$s1', '0x1fc')
    popup0 = popup('$s0', '0x1fc')
    counter = popup('$s1', '0xa4', guard=True)
    intermission = aligned('lw $a2,0x9c($s2)\naddiu $a2,$a2,312',
                           ASCII_MEASURE, ASCII_DRAW, trim=True)
    # The shared Save/Load renderer also draws free space in the header
    # (row 0). Rows 1-3 are the footer's Turns, Funds and Scene values.
    save = aligned('''
        beqz $s4,bypass
        nop
        addiu $24,$zero,1
        beq $s4,$24,turns
        addiu $25,$zero,140
        addiu $24,$zero,2
        beq $s4,$24,turns
        addiu $25,$zero,315
        addiu $25,$zero,410
    turns:
        lw $a2,0x9c($s2)
        addu $a2,$a2,$25
    ''', MEASURE, DRAW, trim=True)

    data, allocated = extend(source, meta, payload)
    assert allocated == start

    def replace(address, fmt, old, new):
        pos = file_offset(source, address)
        actual, = struct.unpack_from(fmt, source, pos)
        assert actual == old, (hex(address), hex(actual), hex(old))
        struct.pack_into(fmt, data, pos, new)
        changes.append({'address': hex(address), 'old': hex(old), 'new': hex(new)})

    def word(address, old, new):
        replace(address, '<I', old, new)

    def jal(address, target, original=DRAW):
        word(address, 0x0c000000 | original >> 2, 0x0c000000 | target >> 2)
        hooks[hex(address)] = hex(target)

    for site in POPUP_S1:
        jal(site, popup1)
    for site in POPUP_S0:
        jal(site, popup0)
    for site in UPGRADE_WIDTHS:
        word(site, 0x24050056, 0x24050078)
    word(0x151744, 0x24020048, 0x24020068)
    jal(0x150fdc, counter)
    for site in INTERMISSION_NUMBERS:
        jal(site, intermission, ASCII_DRAW)
    # Preserve both passes of the original shadowed scene number and title.
    for address, old, new in [(0x492074, 13, 9), (0x492076, 11, 7),
                              (0x492078, 8, 12), (0x49207a, 6, 10)]:
        replace(address, '<H', old, new)
    # The Unit Upgrade heading uses a pointer in the mode-1 draw branch.
    word(0x146a44, 0x3c020049, 0x3c020000 | ((start + 0x8000) >> 16))
    word(0x146a60, 0x24451488, 0x24450000 | (start & 0xffff))
    jal(0x193234, save)
    # Move the Scene label ten pixels to leave room for eight-digit Funds.
    word(0x49cd6c, 314, 324)
    return bytes(data), {'changes': changes, 'hooks': hooks, 'upgrade_title': hex(start),
                         'widths': {'counter': 104, 'upgrade': 120, 'training': 136},
                         'intermission_right': 312,
                         'save_right': {'turns': 140, 'funds': 315, 'scene': 410}}
