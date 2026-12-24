"""Repair the PS2 Parts removal row and Pilot Training screen layouts."""
import json
import struct
from pathlib import Path

import keystone
from insert_text import encode
from fix_ps2_library import file_offset
from ps2_translation_native import extend, sha

ROOT = Path(__file__).resolve().parents[1]
DRAW = 0x130610
MEASURE = 0x1319c0
DESCRIPTION_TABLE = 0x49c330
DESCRIPTION_WIDTH = 232
# Two native lines are available for each skill description.
DESCRIPTIONS = {
    2: ('Raises hit and', 'evasion rates.'),
    4: ('Melee weapon damage', 'and Move increase.'),
    6: ('Ranged weapons gain', 'damage and range.'),
    10: ('Hit, evade, armor, crit', 'rise as HP falls.'),
    12: ('Raises Sword Cut', 'activation rate.'),
    14: ('Raises damage', 'blocked by shields.'),
    22: ('More units can join', 'Assist Attacks.'),
    24: ('Support units can join', 'joint support attacks.'),
    25: ('Each phase, restores', '20% of max SP.'),
    26: ('One extra action', 'per turn.'),
    28: ('At 130 Will, raises', 'pilot and unit stats.'),
    33: ('At 120 Will, auto-casts', 'Effort each phase.'),
    34: ('At 110 Will, raises', 'pilot hit and evasion.'),
    35: ('Funds from kills', 'are multiplied by 1.2.'),
    36: ('At 110 Will, evade up', 'vs. enemy first strikes.'),
    37: ('At player phase start,', 'restores 10% SP.'),
    38: ('If attacking in place,', 'can still move after.'),
    39: ('Attack x1.2', 'at 130 Will.'),
    42: ('Weapons use 80%', 'of their EN.'),
    45: ('At 130 Will, damage', 'taken drops to 80%.'),
    49: ('At 130 Will, raises', 'boarded unit stats.'),
}
for index in (2, 4, 6, 10, 12, 14, 22, 28):
    DESCRIPTIONS[index+1] = DESCRIPTIONS[index]


def patch(source):
    metadata = json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text())
    _, offset, va, _, size, *_ = struct.unpack_from('<8I', source, 148)
    assert offset+size == len(source)
    metadata.update(segment_offset=hex(offset), segment_va=hex(va), segment_bytes=size,
                    target_sha256=sha(source))
    start = (va+size+15) & ~15
    payload = bytearray()
    strings = {}
    for pair in DESCRIPTIONS.values():
        for line in pair:
            if line not in strings:
                strings[line] = start+len(payload)
                payload.extend(encode(line))
    payload.extend(bytes(-len(payload) % 16))
    ks = keystone.Ks(keystone.KS_ARCH_MIPS,
                     keystone.KS_MODE_MIPS64 | keystone.KS_MODE_LITTLE_ENDIAN)

    def code(asm):
        where = start+len(payload)
        payload.extend(bytes(ks.asm('.set noreorder\n.option pic0\n'+asm, where)[0]))
        return where

    # Fit only a name that exceeds its column, keeping glyph height unchanged.
    def fit(width, guard=''):
        bits, = struct.unpack('<I', struct.pack('<f', width-2))
        return code(guard+f'''
            addiu $sp,$sp,-48
            sd $ra,40($sp)
            sd $a0,0($sp)
            sd $a1,8($sp)
            sw $a2,16($sp)
            sw $a3,20($sp)
            sw $8,24($sp)
            lw $24,0($a0)
            sw $24,28($sp)
            jal 0x131ba0
            nop
            ld $a0,0($sp)
            lui $24,{bits>>16}
            ori $24,$24,{bits&65535}
            mtc1 $24,$f1
            c.ole.s $f0,$f1
            bc1t draw
            nop
            div.s $f1,$f1,$f0
            lwc1 $f2,28($sp)
            mul.s $f2,$f2,$f1
            swc1 $f2,0($a0)
        draw:
            ld $a1,8($sp)
            lw $a2,16($sp)
            lw $a3,20($sp)
            jal {DRAW}
            lw $8,24($sp)
            ld $a0,0($sp)
            lw $24,28($sp)
            sw $24,0($a0)
            ld $ra,40($sp)
            jr $ra
            addiu $sp,$sp,48
        bypass:
            j {DRAW}
            nop
        ''')

    held_skill = fit(148, '''
        addiu $24,$zero,0xb7
        bne $fp,$24,bypass
        nop
    ''')
    learned_skill = fit(180)

    def align(prefix):
        # Prefix supplies the target x and a center/right alignment flag.
        return code(prefix+f'''
            addiu $sp,$sp,-48
            sd $ra,40($sp)
            sd $a0,0($sp)
            sw $a2,16($sp)
            sw $a3,20($sp)
            sw $8,24($sp)
            sw $24,28($sp)
        trim:
            lbu $24,0($a1)
            addiu $25,$zero,0x20
            beq $24,$25,ascii
            nop
            addiu $25,$zero,0x81
            bne $24,$25,ready
            nop
            lbu $24,1($a1)
            addiu $25,$zero,0x40
            bne $24,$25,ready
            nop
            b trim
            addiu $a1,$a1,2
        ascii:
            b trim
            addiu $a1,$a1,1
        ready:
            sd $a1,8($sp)
            jal {MEASURE}
            nop
            ld $a0,0($sp)
            ld $a1,8($sp)
            lw $a2,16($sp)
            lw $a3,20($sp)
            lw $8,24($sp)
            lw $24,28($sp)
            beqz $24,position
            nop
            srl $v0,$v0,1
        position:
            subu $a2,$a2,$v0
            ld $ra,40($sp)
            j {DRAW}
            addiu $sp,$sp,48
        bypass:
            j {DRAW}
            nop
        ''')

    raise_footer = align('''
        addiu $24,$zero,0x160
        beq $s6,$24,owned
        nop
        addiu $24,$zero,0x208
        bne $s6,$24,bypass
        nop
        b position_x
        addiu $25,$zero,574
    owned:
        addiu $25,$zero,400
    position_x:
        lw $a2,0x9c($s2)
        addu $a2,$a2,$25
        move $24,$zero
    ''')
    raise_rows = align('''
        addiu $24,$zero,0x150
        beq $s6,$24,result
        nop
        addiu $24,$zero,0x182
        beq $s6,$24,gain
        nop
        addiu $24,$zero,0x208
        bne $s6,$24,bypass
        nop
        b position_x
        addiu $25,$zero,574
    result:
        b position_x
        addiu $25,$zero,366
    gain:
        lw $a2,0x9c($s2)
        addiu $a2,$a2,407
        b align_start
        addiu $24,$zero,1
    position_x:
        lw $a2,0x9c($s2)
        addu $a2,$a2,$25
        move $24,$zero
    align_start:
    ''')
    learn_owned = align('''
        addiu $24,$zero,0x106
        bne $fp,$24,bypass
        nop
        lw $a2,0x9c($s2)
        addiu $a2,$a2,328
        move $24,$zero
    ''')

    data, allocated = extend(source, metadata, payload)
    assert allocated == start
    changes, hooks = [], {}

    def word(address, expected, value):
        pos = file_offset(source, address)
        actual, = struct.unpack_from('<I', source, pos)
        assert actual == expected, (hex(address), hex(actual), hex(expected))
        struct.pack_into('<I', data, pos, value)
        changes.append({'address': hex(address), 'old': hex(actual), 'new': hex(value)})

    def jal(address, target):
        word(address, 0x0c000000 | DRAW>>2, 0x0c000000 | target>>2)
        hooks[hex(address)] = hex(target)

    for address, target in [(0x18bed8, held_skill), (0x18c154, learned_skill),
                            (0x18a3b8, raise_footer), (0x18a56c, raise_rows),
                            (0x18c3e4, learn_owned)]:
        jal(address, target)
    # Label positions in the actual Raise Stats descriptor list.
    word(0x49b994, 276, 225)
    word(0x49b9a4, 446, 410)
    # The shorter existing PP Cost label fits over the Learn Skills costs.
    word(0x49bc50, 0x779f91, 0x779f71)

    for index, pair in sorted(DESCRIPTIONS.items()):
        for row, line in enumerate(pair):
            address = DESCRIPTION_TABLE+index*8+row*4
            old, = struct.unpack_from('<I', source, file_offset(source, address))
            word(address, old, strings[line])

    # Preserve the earlier explicit Unit Upgrade title, and localize both
    # original standalone literals for any alternate draw paths.
    for address in (0x491488, 0x49ae70):
        pos = file_offset(source, address)
        assert source[pos:pos+16] == 'ユニット改造'.encode('cp932').ljust(16, b'\0')
        data[pos:pos+16] = encode('Upgrade').ljust(16, b'\0')
        changes.append({'address': hex(address), 'english': 'Upgrade'})

    # The original Remove literal is now 13 bytes including its terminator.
    # Copy through the NUL into the existing 256-byte row instead of copying
    # the original Japanese string's seven bytes.
    address = 0x1907c4
    removal, _ = ks.asm('''
        .set noreorder
        .option pic0
        lui $v1,0x78
        addiu $v1,$v1,-0x467f
        addiu $a0,$sp,0x90
    copy:
        lbu $v0,0($v1)
        addiu $v1,$v1,1
        sb $v0,0($a0)
        bnez $v0,copy
        addiu $a0,$a0,1
        j 0x190888
        nop
        nop
    ''', address)
    before = bytes.fromhex('7800033c81b963242d2060000000628c2d288000040083940600a4909000a2af9400a3a7270000109600a4a3')
    pos = file_offset(source, address)
    assert len(removal) == 44
    assert source[pos:pos+44] == before
    data[pos:pos+44] = bytes(removal)
    changes.append({'address': hex(address), 'bytes': 44, 'english': 'Remove'})

    return bytes(data), {'changes': changes, 'hooks': hooks,
                         'description_width': DESCRIPTION_WIDTH, 'description_table': hex(DESCRIPTION_TABLE),
                         'description_rows_changed': len(DESCRIPTIONS)}
