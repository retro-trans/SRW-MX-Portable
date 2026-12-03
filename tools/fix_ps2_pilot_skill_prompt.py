"""Copy the PS2 Learn Skills prompt prefix through its terminator."""

import copy
import struct

import keystone

from fix_ps2_library import file_offset
from ps2_font4x import FILE_BIAS
from ps2_translation_native import extend, sha


PREFIX_VA = 0x77BE4D
SUFFIX_VA = 0x77AAD5
PREFIX = 'Will learn “'
SCRATCH_VA = 0x6FA9F0


def patch(baseline, metadata):
    metadata = copy.deepcopy(metadata)
    heap = metadata['heap_start']
    prefix_offset = file_offset(baseline, PREFIX_VA)
    suffix_offset = file_offset(baseline, SUFFIX_VA)
    assert baseline[prefix_offset:baseline.index(0, prefix_offset)].decode('cp932') == (
        'Ｗｉｌｌ　ｌｅａｒｎ　“'
    )
    assert baseline[suffix_offset:suffix_offset + 5] == '“．'.encode('cp932') + b'\0'

    # The original three-byte copy assumes an aligned opening quote and NUL.
    # The English prefix is longer and starts at an odd address.
    # A1 holds the source and A2 the destination. Keep V0 and V1 live for
    # the original skill lookup after the delay slot at 0x18d348.
    assembler = keystone.Ks(
        keystone.KS_ARCH_MIPS, keystone.KS_MODE_MIPS64 | keystone.KS_MODE_LITTLE_ENDIAN
    )
    helper_va = (int(metadata['segment_va'], 16) + metadata['segment_bytes'] + 15) & ~15
    code, _ = assembler.asm('''
        .set noreorder
        .option pic0
    copy:
        lbu $a3, 0($a1)
        addiu $a1, $a1, 1
        sb $a3, 0($a2)
        bnez $a3, copy
        addiu $a2, $a2, 1
        jr $ra
        nop
    ''', helper_va)
    data, start = extend(baseline, metadata, bytes(code))
    assert start == helper_va and metadata['heap_start'] == heap

    words = (
        (0x18D31C, 0x90460002, 0),  # Remove the fixed terminator load.
        (0x18D324, 0x94450000, 0x00402825),  # move $a1, $v0
        (0x18D33C, 0xA2260002, 0x02203025),  # move $a2, $s1
        (0x18D344, 0xA6250000, 0x0C000000 | (helper_va >> 2)),
    )
    for va, old, new in words:
        offset = va - FILE_BIAS
        assert struct.unpack_from('<I', baseline, offset)[0] == old, hex(va)
        struct.pack_into('<I', data, offset, new)
    # This closing fragment has one native caller, the same skill prompt.
    data[suffix_offset:suffix_offset + 2] = '”'.encode('cp932')
    ranges = [[va - FILE_BIAS, va - FILE_BIAS + 4] for va, _, _ in words]
    ranges.append([suffix_offset, suffix_offset + 2])
    result = bytes(data)
    metadata['target_sha256'] = sha(result)
    return result, metadata, {
        'helper_va': hex(helper_va), 'helper_bytes': len(code),
        'prefix_va': hex(PREFIX_VA), 'prefix': PREFIX, 'suffix': '”.',
        'scratch_va': hex(SCRATCH_VA), 'byte_ranges': sorted(ranges),
        'heap_boundary_preserved': True,
    }
