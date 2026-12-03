"""Run the PS2 Level Up writer and Parts name draw with native font code."""

import struct
import unicodedata

from unicorn import UC_HOOK_CODE
from unicorn import mips_const as reg

from fix_ps2_screen_layout import LEVEL_ROWS, LEVEL_STRIDE, PART_DRAW, PART_WIDTH
from insert_text import encode
from static2_extract import sections, strtable
from verify_ps2_font import machine


RETURN = 0x920000
REGISTER_ARGS = (reg.UC_MIPS_REG_A0, reg.UC_MIPS_REG_A1, reg.UC_MIPS_REG_A2, reg.UC_MIPS_REG_A3)


def word(vm, address):
    return struct.unpack('<I', vm.mem_read(address, 4))[0]


def text(vm, address):
    raw = bytes(vm.mem_read(address, 256))
    return raw[:raw.index(0)]


def call(vm, address, *values):
    for register, value in zip(REGISTER_ARGS, values):
        vm.reg_write(register, value)
    vm.reg_write(reg.UC_MIPS_REG_RA, RETURN)
    vm.emu_start(address, RETURN, count=25000)
    assert vm.reg_read(reg.UC_MIPS_REG_PC) == RETURN


def level_up(data, rows, stride):
    vm = machine(data, reg.UC_CPU_MIPS64_MIPS64R2_GENERIC)
    root, fixture, names, manager = 0x900000, 0x950000, 0x960000, 0x970000
    window = root + 0x9C90
    vm.mem_write(root + 0x28, struct.pack('<I', manager))
    vm.mem_write(manager + 0x200C, struct.pack('<I', 0x980000))
    skills = ['??????', 'Sword Cut Lv', 'Shield Defense Lv', 'Assist Attack Lv', 'In-fight+', '']
    ranks = [0, 1, 2, 1, 10, 0]
    ids = [1, 14, 10, 22, 5, 0]
    pilot, spirit = names + 0x2000, names + 0x2100
    vm.mem_write(pilot, encode('Kaine'))
    vm.mem_write(spirit, encode('Fortitude'))
    fields = bytearray(0x9C)
    struct.pack_into('<II', fields, 0, pilot, 11)
    struct.pack_into('<I', fields, 0x50, 12)
    for i, (skill, level, ident) in enumerate(zip(skills, ranks, ids)):
        if ident:
            vm.mem_write(names + ident * 256, encode(skill))
        for offset, v in ((0x08, 1), (0x20, 1), (0x38, level), (0x54, 1),
                          (0x6C, ident), (0x84, level)):
            struct.pack_into('<I', fields, offset + i * 4, v)
    vm.mem_write(fixture, bytes(fields))
    before_rows = bytes(vm.mem_read(rows - 1, 1))
    after_rows = bytes(vm.mem_read(rows + LEVEL_ROWS * stride, 1))
    vm.mem_write(rows, b'\xA5' * (LEVEL_ROWS * stride))
    vm.reg_write(reg.UC_MIPS_REG_GP, 0x9F0000)
    draws = []
    titles = []

    def stub(u, pc, size, _):
        a0, a1, a2, a3 = [u.reg_read(r) for r in REGISTER_ARGS]
        result = None
        if pc == 0x332730:
            result = spirit
        elif pc == 0x3325D0:
            result = a1
        elif pc == 0x3325F0:
            result = int(a1 != 1)
        elif pc == 0x332838:
            result = names + a1 * 256
        elif pc == 0x36AE10:
            raw = text(u, a1)
            u.mem_write(a0, raw + b'\0')
        elif pc == 0x36A980:
            template = text(u, a1)
            if template == b'%s%s':
                raw = text(u, a2) + text(u, a3)
            else:
                raw = template % a2
            u.mem_write(a0, raw + b'\0')
            result = len(raw)
        elif pc == 0x143A00:
            titles.append(text(u, a1))
        elif pc in (0x130610, 0x130D78):
            draws.append((a2, a3, text(u, a1)))
        elif pc not in (0x153FB8, 0x12EE18, 0x143460, 0x143318, 0x12C170,
                       0x143870, 0x1441C0, 0x143F00, 0x14FEB0, 0x131958):
            return
        if result is not None:
            u.reg_write(reg.UC_MIPS_REG_V0, result)
        u.reg_write(reg.UC_MIPS_REG_PC, u.reg_read(reg.UC_MIPS_REG_RA))

    vm.hook_add(UC_HOOK_CODE, stub)
    call(vm, 0x22E2B8, root, fixture)
    expected = [encode(name + (str(rank) if rank else ''))[:-1]
                for name, rank in zip(skills, ranks)]
    expected[-1] = encode('--------')[:-1]
    pointers = struct.unpack('<6I', vm.mem_read(window + 0x26C, 24))
    assert list(pointers) == [rows + i * stride for i in range(LEVEL_ROWS)]
    actual = [text(vm, pointer) for pointer in pointers]
    call(vm, 0x154188, window)
    assert len(titles) == 1
    if stride == LEVEL_STRIDE:
        assert actual == expected, actual
        for pointer, raw in zip(pointers, actual):
            unused = stride - len(raw) - 1
            assert vm.mem_read(pointer + len(raw) + 1, unused) == b'\xA5' * unused
        assert vm.mem_read(rows - 1, 1) == before_rows
        assert vm.mem_read(rows + LEVEL_ROWS * stride, 1) == after_rows
        skill_draws = [value for x, _, value in draws if x == 0xAA]
        assert skill_draws == expected and titles == [encode('Level Up')[:-1]], (skill_draws, titles)
    else:
        assert actual[2] != expected[2] and actual[3] != expected[3], actual
        assert titles[0] != encode('Level Up')[:-1]
    return {'title': titles[0].decode('cp932'), 'skill_rows': [
        unicodedata.normalize('NFKC', raw.decode('cp932', errors='replace')) for raw in actual
    ]}


def parts(data, fix):
    source = sections(fix, 0)
    strings = source['Strg']
    names = strtable(fix, strings[0], strings[2])
    start, size, count = source['Part']
    stride = (size - 12) // count
    native_parts = [names[struct.unpack_from('<H', fix, start + 12 + i * stride)[0]]
                    for i in range(count)]
    vm = machine(data, reg.UC_CPU_MIPS64_MIPS64R2_GENERIC)
    context, pointer = 0x900000, 0x910000
    font = struct.pack('<2f', 24, 24) + bytes(0x30) + struct.pack('<I', 1)
    vm.mem_write(context, font)
    captures = []

    def draw(u, pc, size, _):
        if pc == 0x130610:
            assert tuple(u.reg_read(r) for r in REGISTER_ARGS) == (context, pointer, 350, 64)
            assert u.reg_read(reg.UC_MIPS_REG_T0) & 0xFFFFFFFF == 0xFFFFFFFF
            captures.append(struct.unpack('<2f', u.mem_read(context, 8)))
            u.reg_write(reg.UC_MIPS_REG_PC, u.reg_read(reg.UC_MIPS_REG_RA))

    vm.hook_add(UC_HOOK_CODE, draw)

    def width():
        call(vm, 0x131BA0, context, pointer)
        return struct.unpack('<f', struct.pack('<I', vm.reg_read(reg.UC_MIPS_REG_F0) & 0xFFFFFFFF))[0]

    results = []
    for name in [*native_parts, '--------']:
        vm.mem_write(pointer, name.encode('cp932') + b'\0')
        before = width()
        vm.reg_write(reg.UC_MIPS_REG_T0, 0xFFFFFFFF)
        # Exercise the real draw-site call and its Y-coordinate delay slot.
        for register, value in zip(REGISTER_ARGS, (context, pointer, 350, 16)):
            vm.reg_write(register, value)
        vm.emu_start(PART_DRAW, PART_DRAW + 8, count=25000)
        assert vm.reg_read(reg.UC_MIPS_REG_PC) == PART_DRAW + 8
        horizontal, vertical = captures[-1]
        assert vm.mem_read(context, len(font)) == font and vertical == 24
        vm.mem_write(context, struct.pack('<f', horizontal))
        after = width()
        vm.mem_write(context, font)
        assert after <= PART_WIDTH + 0.001, (name, before, after)
        assert abs(after - min(before, PART_WIDTH)) < 0.001
        results.append({'name': unicodedata.normalize('NFKC', name), 'before': before, 'after': after})
    for name in ('High Performance Sight', 'Anti-Beam Coating'):
        assert next(row for row in results if row['name'] == name)['before'] > PART_WIDTH
    return results


def verify(before, after, fix, resources):
    return {'baseline_level_up': level_up(before, 0x7058E8, 32),
            'fixed_level_up': level_up(after, int(fix['level_up']['rows_va'], 16), LEVEL_STRIDE),
            'parts_names': parts(after, resources)}
