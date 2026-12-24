"""Restore the stage labels drawn by the PS2 Objectives footer."""
import json
import struct
from pathlib import Path

from fix_ps2_library import file_offset
from insert_text import encode
from ps2_translation_native import extend, sha

ROOT = Path(__file__).resolve().parents[1]
STAGE_NUMBER_X = 76


def patch(source):
    meta = json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text())
    _, offset, va, _, size, *_ = struct.unpack_from('<8I', source, 148)
    assert offset+size == len(source)
    meta.update(segment_offset=hex(offset), segment_va=hex(va), segment_bytes=size,
                target_sha256=sha(source))
    stage = encode('Stage')
    final = encode('Final Stage')
    payload = stage+final+b'%d\0'
    data, start = extend(source, meta, payload)
    changes = []

    def word(address, expected, replacement):
        pos = file_offset(source, address)
        actual, = struct.unpack_from('<I', source, pos)
        assert actual == expected, (hex(address), hex(actual), hex(expected))
        struct.pack_into('<I', data, pos, replacement)
        changes.append({'address': hex(address), 'old': hex(expected), 'new': hex(replacement)})

    def pointer(high, low, old, new):
        word(high, 0x3c050000 | ((old+0x8000)>>16), 0x3c050000 | ((new+0x8000)>>16))
        word(low, 0x24a50000 | (old&0xffff), 0x24a50000 | (new&0xffff))

    # The translation blanked the Japanese prefix/suffix pairs. Supply one
    # English label per branch and leave the separate suffix draws empty.
    pointer(0x153e40, 0x153e4c, 0x77a80f, start)
    pointer(0x153ee4, 0x153eec, 0x77a80f, start+len(stage))
    pointer(0x153ea4, 0x153eac, 0x4c19a0, start+len(stage)+len(final))
    word(0x153ec4, 0x24c6002c, 0x24c60000 | STAGE_NUMBER_X)
    return bytes(data), {'changes': changes, 'labels': ['Stage', 'Final Stage'],
                         'number_x_offset': STAGE_NUMBER_X}
