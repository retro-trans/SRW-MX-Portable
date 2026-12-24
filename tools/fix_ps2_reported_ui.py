"""Correct the PS2 v0.9.8 status, rename, weapon and spirit screens."""
import json
import struct
import unicodedata
from pathlib import Path

import keystone
from insert_text import encode
from fix_ps2_library import file_offset, sentences
from ps2_translation_native import extend, sha
from static2_extract import sections, strtable

ROOT = Path(__file__).resolve().parents[1]
SPIRITS = ('Ac', 'Me', 'Fl', 'Fc', 'Sn', 'SH', 'IW', 'Ef', 'Lu', 'HB', 'Di', 'Aw', 'So', 'Ft', 'DH')
ALIASES = {'Shield Defense Lv': 'Shield Def Lv', 'Shield Defense+': 'Shield Def+',
           'Assist Attack Lv': 'Assist Atk Lv', 'Assist Attack+': 'Assist Atk+',
           'Competitive Spirit': 'Comp. Spirit'}
SPIRIT_DESCRIPTIONS = {
    8869: 'For one turn, your attacks hit 100% of the time.',
    8870: "Target's Flash takes priority.",
    8872: 'Leaves the enemy at 10 HP instead of destroying it.',
    8873: "Only works if your Skill exceeds the enemy's.",
    8874: 'Halves enemy hit rate for one turn. Sure Hit takes',
    8875: 'priority.',
    8876: 'Deals 2.5x damage once. Cannot be combined',
    8877: 'with Hot Blood.',
    8880: 'Range +2 once, except for range-1 and',
    8881: 'MAP weapons.',
    8882: 'Grants Accel, Hot Blood, Flash, Sure Hit, Yell,',
    8883: 'Effort and Luck at once.',
    8887: 'Negates enemy Support Defend and special defenses',
    8888: 'once.',
    8898: 'Shows enemy stats, container and retreat HP%',
    8899: 'if applicable.',
}


def patch(source, fix):
    meta = json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text())
    _, offset, va, _, size, *_ = struct.unpack_from('<8I', source, 148)
    assert offset + size == len(source)
    meta.update(segment_offset=hex(offset), segment_va=hex(va), segment_bytes=size, target_sha256=sha(source))
    start = (va + size + 15) & ~15
    payload = bytearray(6 * 256)
    assembler = keystone.Ks(keystone.KS_ARCH_MIPS, keystone.KS_MODE_MIPS64 | keystone.KS_MODE_LITTLE_ENDIAN)
    sites = {}

    def wrapper(site, guard, width, center=None, trim=False, fallback=0x130610):
        address = start + len(payload)
        bits, = struct.unpack('<I', struct.pack('<f', width))
        adjust = ''
        if center is not None:
            adjust = f'''
                mfc1 $t9, $f0
                mtc1 $t9, $f2
                lui $t9, 0x3f00
                mtc1 $t9, $f3
                mul.s $f2, $f2, $f3
                cvt.w.s $f2, $f2
                mfc1 $t9, $f2
                addiu $a2, $a2, {center}
                subu $a2, $a2, $t9
            '''
        strip = '''
            trim_loop:
                lbu $t8, 0($a1)
                addiu $t9, $zero, 0x20
                beq $t8, $t9, ascii_space
                nop
                addiu $t9, $zero, 0x81
                bne $t8,$t9, trimmed
                nop
                lbu $t8, 1($a1)
                addiu $t9, $zero, 0x40
                bne $t8,$t9, trimmed
                nop
                addiu $a1,$a1,2
                b trim_loop
                nop
            ascii_space:
                addiu $a1,$a1,1
                b trim_loop
                nop
            trimmed:
        ''' if trim else ''
        asm = f'''
            .set noreorder
            .option pic0
            {guard}
            {strip}
            addiu $sp,$sp,-64
            sd $ra,56($sp)
            sd $a0,0($sp)
            sd $a1,8($sp)
            sw $a2,16($sp)
            sw $a3,20($sp)
            sw $8,24($sp)
            lw $t8,0($a0)
            sw $t8,28($sp)
            lw $t8,4($a0)
            sw $t8,32($sp)
            jal 0x131ba0
            nop
            ld $a0,0($sp)
            ld $a1,8($sp)
            lw $a2,16($sp)
            lw $a3,20($sp)
            lw $8,24($sp)
            lui $t8,{bits >> 16}
            ori $t8,$t8,{bits & 65535}
            mtc1 $t8,$f1
            c.ole.s $f0,$f1
            bc1t fit_done
            nop
            div.s $f2,$f1,$f0
            lwc1 $f3,28($sp)
            mul.s $f3,$f3,$f2
            swc1 $f3,0($a0)
            lwc1 $f4,32($sp)
            mul.s $f5,$f4,$f2
            swc1 $f5,4($a0)
            sub.s $f4,$f4,$f5
            lui $t8,0x3f45
            ori $t8,$t8,0x5555
            mtc1 $t8,$f6
            mul.s $f4,$f4,$f6
            cvt.w.s $f4,$f4
            mfc1 $t8,$f4
            addu $a3,$a3,$t8
            mov.s $f0,$f1
        fit_done:
            {adjust}
            jal 0x130610
            nop
            ld $a0,0($sp)
            lw $t8,28($sp)
            sw $t8,0($a0)
            lw $t8,32($sp)
            sw $t8,4($a0)
            ld $ra,56($sp)
            jr $ra
            addiu $sp,$sp,64
        bypass:
            j {fallback}
            nop
        '''
        payload.extend(bytes(assembler.asm(asm, address)[0]))
        sites[site] = (address, width, center, fallback)

    # Only the single-letter weapon flags use the compact square cell.
    wrapper(0x17348c, '''
        beqz $s6,bypass
        nop
        lbu $t8,2($a1)
        bnez $t8,bypass
        nop
        lbu $t8,0($a1)
        addiu $t9,$zero,0x82
        bne $t8,$t9,bypass
        nop
        lbu $t8,1($a1)
        sltiu $t9,$t8,0x60
        bnez $t9,bypass
        nop
        sltiu $t9,$t8,0x7a
        beqz $t9,bypass
        nop
    ''', 16, 9, fallback=0x7d2ef0)
    wrapper(0x172ba4, 'addiu $t8,$zero,174\nbne $s2,$t8,bypass\nnop', 40, 15, True)
    wrapper(0x170570, '''
        lw $t8,0x9c($s1)
        addiu $t8,$t8,294
        bne $a2,$t8,bypass
        nop
    ''', 36, 5, True)
    wrapper(0x170914, '''
        sltiu $t8,$s2,2
        bnez $t8,bypass
        nop
        sltiu $t8,$s2,8
        beqz $t8,bypass
        nop
    ''', 68, fallback=0x776280)
    wrapper(0x198dc4, '', 18, 9)
    # All three paths from the detail descriptor renderer use the same row pointer.
    for at in (0x16f9f4, 0x16fa98, 0x16fae8):
        wrapper(at, f'''
            lui $t8,{start >> 16}
            ori $t8,$t8,{start & 65535}
            sltu $t9,$a1,$t8
            bnez $t9,bypass
            nop
            addiu $t8,$t8,1536
            sltu $t9,$a1,$t8
            beqz $t9,bypass
            nop
        ''', 155)
    data, allocated = extend(source, meta, payload)
    assert allocated == start
    changes = []

    def word(addr, old, new):
        pos = file_offset(source, addr)
        assert struct.unpack_from('<I', source, pos)[0] == old, hex(addr)
        struct.pack_into('<I', data, pos, new)
        changes.append((hex(addr), old, new))

    def string(addr, old, new):
        pos = file_offset(source, addr)
        before = source[pos:source.index(0, pos)+1]
        assert unicodedata.normalize('NFKC', before[:-1].decode('cp932')) == old, hex(addr)
        after = encode(new)
        assert len(after) <= len(before)
        data[pos:pos+len(before)] = after.ljust(len(before), b'\0')
        changes.append((hex(addr), old, new))

    for addr in (0x4954ac, 0x4954b8):
        word(addr, 32, 19)
    for addr in (0x4955b8, 0x4957d8, 0x495988):
        word(addr, 30, 12)
    string(0x778712, 'Next Field', 'Field')
    # Center the choices in the 240-pixel-wide selection window.
    for addr in (0x4973ec, 0x497590):
        word(addr, 106, 109)
    for addr in (0x4973f8, 0x49759c):
        word(addr, 132, 150)
    for addr in (0x7cff62, 0x4c0ce0, 0x4c1c70, 0x4c1d70):
        string(addr, 'Sp', 'S')
    word(0x499348, 471, 469)
    for row in range(6):
        word(0x4989c4+row*24, 292, 284)
        word(0x4989d0+row*24, 346, 331)
    # The original 32-byte scratch row could overwrite the next skill's name.
    word(0x16f620, 0x00049940, 0x00049a00)
    high, low = (start+0x8000)>>16, start&65535
    for addr in (0x16f630, 0x16f65c):
        old, = struct.unpack_from('<I', source, file_offset(source, addr))
        assert old&65535 == 0x71
        word(addr, old, (old&0xffff0000)|high)
    for addr in (0x16f634, 0x16f680, 0x16f6a4, 0x16f6b8, 0x16f6cc):
        old, = struct.unpack_from('<I', source, file_offset(source, addr))
        assert old&65535 == 0x3210
        word(addr, old, (old&0xffff0000)|low)
    for addr, (target, _, _, fallback) in sites.items():
        word(addr, 0x0c000000 | fallback>>2, 0x0c000000 | target>>2)
    # These literals have 8-byte reservations, including the terminator.
    for i, (jp, en) in enumerate(zip('加手閃集狙必鉄努幸熱撹覚魂不直', SPIRITS)):
        addr = 0x4c2760 + i*8
        pos = file_offset(source, addr)
        assert source[pos:pos+8] == jp.encode('cp932').ljust(8, b'\0')
        data[pos:pos+8] = encode(en).ljust(8, b'\0')
        changes.append((hex(addr), jp, en))
    # Compact status retrieves the global display-name strings from FIX00.
    # Abbreviate the two unusually long skill families, preserving their levels.
    fix_out = bytearray(fix)
    sec = sections(fix,0)
    strg, _, n = sec['Strg']
    for i, name in enumerate(strtable(fix,strg,n)):
        old = unicodedata.normalize('NFKC',name)
        new = ALIASES.get(old)
        if new and new != old:
            pos = strg + struct.unpack_from('<I',fix,strg+12+4*i)[0]
            before = fix[pos:fix.index(0,pos)+1]
            after = encode(new)
            assert len(after) <= len(before)
            fix_out[pos:pos+len(before)] = after.ljust(len(before),b'\0')
            changes.append((f'Strg:{i}',old,new))
    # Keep the native table and database skill names consistent.
    for i in range(52):
        pointer, = struct.unpack_from('<I',source,file_offset(source,0x470e18+i*4))
        pos = file_offset(source,pointer)
        old = unicodedata.normalize('NFKC',source[pos:source.index(0,pos)].decode('cp932'))
        if old in ALIASES and ALIASES[old] != old:
            string(pointer,old,ALIASES[old])
    rows, pointers = sentences(fix,source)
    for i, new in SPIRIT_DESCRIPTIONS.items():
        assert not pointers[i]&0x80000000
        pos = sec['Sent'][0]+pointers[i]
        after = encode(new)
        assert len(after)<=len(rows[i])
        fix_out[pos:pos+len(rows[i])] = after.ljust(len(rows[i]),b'\0')
        changes.append((f'Sent:{i}',unicodedata.normalize('NFKC',rows[i][:-1].decode('cp932')),new))
    meta['target_sha256'] = sha(data)
    return bytes(data), bytes(fix_out), meta, {'changes':changes,'wrappers':sites,'skill_rows':start}
