"""Localize the PS2 Level Up heading and fit the Parts inventory column."""

import copy
import struct

import keystone

from insert_text import encode
from ps2_font4x import FILE_BIAS
from ps2_translation_native import extend, sha


LEVEL_ROWS = 6
LEVEL_STRIDE = 256
PART_NAME_X = 0x158
PART_COUNT_X = 0x1FE
PART_WIDTH = PART_COUNT_X - PART_NAME_X - 8
PART_DRAW = 0x1909DC


def patch(source, metadata):
    metadata = copy.deepcopy(metadata)
    start = (int(metadata['segment_va'], 16) + metadata['segment_bytes'] + 15) & ~15
    # The other Level Up formatter already gives each skill a 256-byte row.
    rows = start
    title = rows + LEVEL_ROWS * LEVEL_STRIDE
    payload = bytearray(LEVEL_ROWS * LEVEL_STRIDE)
    payload += encode('Level Up')
    payload += bytes(-len(payload) % 16)
    wrapper = start + len(payload)
    width_bits, = struct.unpack('<I', struct.pack('<f', PART_WIDTH))
    assembler = keystone.Ks(
        keystone.KS_ARCH_MIPS, keystone.KS_MODE_MIPS64 | keystone.KS_MODE_LITTLE_ENDIAN
    )
    # Fit horizontally, keeping the font height, origin, color and draw mode.
    code, _ = assembler.asm(f'''
        .set noreorder
        .option pic0
        addiu $sp, $sp, -64
        sd $ra, 56($sp)
        sd $a0, 0($sp)
        sd $a1, 8($sp)
        sw $a2, 16($sp)
        sw $a3, 20($sp)
        sw $8, 24($sp)
        lw $t8, 0($a0)
        sw $t8, 28($sp)
        jal 0x131ba0
        nop
        lui $t8, {width_bits >> 16}
        mtc1 $t8, $f1
        c.ole.s $f0, $f1
        bc1t draw
        ld $a0, 0($sp)
        div.s $f2, $f1, $f0
        lwc1 $f3, 28($sp)
        mul.s $f3, $f3, $f2
        swc1 $f3, 0($a0)
    draw:
        ld $a1, 8($sp)
        lw $a2, 16($sp)
        lw $a3, 20($sp)
        jal 0x130610
        lw $8, 24($sp)
        ld $a0, 0($sp)
        lw $t8, 28($sp)
        sw $t8, 0($a0)
        ld $ra, 56($sp)
        jr $ra
        addiu $sp, $sp, 64
    ''', wrapper)
    payload += bytes(code)
    data, allocated = extend(source, metadata, payload)
    assert allocated == start

    changes = []

    def word(va, before, after):
        offset = va - FILE_BIAS
        assert struct.unpack_from('<I', source, offset)[0] == before, hex(va)
        struct.pack_into('<I', data, offset, after)
        changes.append([offset, offset + 4])

    row_hi, row_lo = (rows + 0x8000) >> 16, rows & 0xFFFF
    for high_at, low_at, register in (
        (0x22E474, 0x22E478, 5),
        (0x22E52C, 0x22E530, 5),
        (0x22E578, 0x22E580, 8),
        (0x22E684, 0x22E68C, 6),
    ):
        lui = 0x3C000000 | register << 16
        addiu = 0x24000000 | register << 21 | register << 16
        word(high_at, lui | 0x70, lui | row_hi)
        word(low_at, addiu | 0x58E8, addiu | row_lo)
    for va, reg in ((0x22E7A4, 5), (0x22E7AC, 6), (0x22E7BC, 8), (0x22E7C0, 3)):
        addiu = 0x24000000 | reg << 21 | reg << 16
        word(va, addiu | 32, addiu | LEVEL_STRIDE)
    word(0x154268, 0x3C050049, 0x3C050000 | (title + 0x8000) >> 16)
    word(0x154274, 0x24A52AD8, 0x24A50000 | (title & 0xFFFF))
    word(PART_DRAW, 0x0C04C184, 0x0C000000 | wrapper >> 2)
    for va in (0x100180, 0x100188):
        offset = va - FILE_BIAS
        if source[offset:offset + 4] != data[offset:offset + 4]:
            changes.append([offset, offset + 4])
    result = bytes(data)
    metadata['target_sha256'] = sha(result)
    return result, metadata, {
        'byte_ranges': sorted(changes),
        'level_up': {'rows_va': hex(rows), 'row_count': LEVEL_ROWS, 'row_bytes': LEVEL_STRIDE,
                     'title': 'Level Up', 'title_va': hex(title)},
        'parts': {'draw_site': hex(PART_DRAW), 'wrapper_va': hex(wrapper),
                  'width_budget': PART_WIDTH, 'first_count_x': PART_COUNT_X},
    }
