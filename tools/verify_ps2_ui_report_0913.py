"""Exercise the new PS2 draw paths using the native font width routines."""
import struct

from unicorn import UC_HOOK_CODE, mips_const as reg
from insert_text import encode
from verify_ps2_font import machine
from verify_ps2_screen_layout import call
from fix_ps2_ui_report_0913 import (
    DRAW, MEASURE, ASCII_DRAW, ASCII_MEASURE, COUNTER_VTABLE,
    POPUP_S0, POPUP_S1, INTERMISSION_NUMBERS,
)


def verify(elf, report):
    vm = machine(elf, reg.UC_CPU_MIPS64_5KF)
    ctx, ptr, obj = 0x900000, 0x910000, 0x930000
    font = struct.pack('<2f', 24, 24) + bytes(0x4c)
    out = []

    def hook(u, pc, size, _):
        if pc not in (DRAW, ASCII_DRAW):
            return
        a0, a1, x, y = [u.reg_read(k) for k in
                        (reg.UC_MIPS_REG_A0, reg.UC_MIPS_REG_A1,
                         reg.UC_MIPS_REG_A2, reg.UC_MIPS_REG_A3)]
        raw = bytes(u.mem_read(a1, 128)).split(b'\0')[0]
        out.append((pc, raw, x, y, bytes(u.mem_read(a0, 0x54))))
        u.reg_write(reg.UC_MIPS_REG_PC, u.reg_read(reg.UC_MIPS_REG_RA))

    vm.hook_add(UC_HOOK_CODE, hook)
    vm.mem_write(obj, bytes(0x400))
    origin = 100
    vm.mem_write(obj+0x9c, struct.pack('<I', origin))

    def dest(site):
        return int(report['hooks'][hex(site)], 16)

    def measure(raw, context, ascii=False):
        vm.mem_write(ctx, context)
        vm.mem_write(ptr, raw+b'\0')
        call(vm, ASCII_MEASURE if ascii else MEASURE, ctx, ptr)
        return vm.reg_read(reg.UC_MIPS_REG_V0)

    def draw(site, raw, context=font, x=200, y=64):
        vm.mem_write(ctx, context)
        vm.mem_write(ptr, raw+b'\0')
        call(vm, dest(site), ctx, ptr, x, y)
        assert bytes(vm.mem_read(ctx, 0x54)) == context
        return out[-1]

    results = []
    for site in (*POPUP_S1, *POPUP_S0, 0x150fdc):
        owner = reg.UC_MIPS_REG_S0 if site in POPUP_S0 else reg.UC_MIPS_REG_S1
        if site == 0x150fdc:
            width, offset, labels = 104, 0xa4, ('Counter', 'Def', 'Eva')
            vm.mem_write(obj+0x24, struct.pack('<I', COUNTER_VTABLE))
        elif site in (0x167870, 0x1691b0):
            width, offset, labels = 136, 0x1fc, ('Raise Stats', 'Learn Skills')
        else:
            width, offset, labels = 120, 0x1fc, ('Status', 'Weapons', 'Shield')
        vm.mem_write(obj+offset, struct.pack('<I', width))
        for label in labels:
            vm.reg_write(owner, obj)
            pc, raw, x, y, context = draw(site, encode(label)[:-1])
            pixels = measure(raw, context)
            assert pc == DRAW and raw == encode(label)[:-1] and y == 64
            assert x-origin >= 8 and origin+width-x-pixels >= 8
            assert abs(x+pixels/2-origin-width/2) <= 1
            results.append({'site': hex(site), 'label': label,
                            'width': pixels, 'left': x-origin, 'frame_width': width})

    # Other menus using the generic draw call still receive the original x.
    vm.mem_write(obj+0x24, struct.pack('<I', COUNTER_VTABLE+4))
    vm.reg_write(reg.UC_MIPS_REG_S1, obj)
    assert draw(0x150fdc, encode('Other')[:-1])[2] == 200

    for site in INTERMISSION_NUMBERS:
        context = struct.pack('<2f', 12, 24) + bytes(0x4c)
        for value in ('0', '1', '12', '9999', '99999999'):
            vm.reg_write(reg.UC_MIPS_REG_S2, obj)
            pc, raw, x, y, actual = draw(site, value.rjust(8).encode('ascii'), context)
            pixels = measure(raw, actual, ascii=True)
            assert pc == ASCII_DRAW and raw == value.encode('ascii') and y == 64
            assert x+pixels == origin+312 and x >= origin+200
            results.append({'site': hex(site), 'value': value, 'right': x+pixels-origin})

    for index, name, values, left, right in [
        (1, 'Turns', ('----', '0', '9999'), 80, 140),
        (2, 'Funds', ('--------', '0', '99999999'), 211, 315),
        (3, 'Scene', ('--', '0', '58'), 384, 410),
    ]:
        for value in values:
            vm.reg_write(reg.UC_MIPS_REG_S2, obj)
            vm.reg_write(reg.UC_MIPS_REG_S4, index)
            pc, raw, x, y, actual = draw(0x193234, encode('  '+value)[:-1])
            pixels = measure(raw, actual)
            assert pc == DRAW and raw == encode(value)[:-1] and y == 64
            assert x-origin >= left and x+pixels == origin+right
            results.append({'save_field': name, 'value': value, 'left': x-origin, 'right': right})
    vm.reg_write(reg.UC_MIPS_REG_S4, 0)
    assert draw(0x193234, encode('----')[:-1])[2] == 200

    title = int(report['upgrade_title'], 16)
    assert bytes(vm.mem_read(title, len(encode('Unit Upgrade')))) == encode('Unit Upgrade')
    assert struct.unpack('<6h', vm.mem_read(0x492070, 12)) == (13, 11, 9, 7, 12, 10)
    assert struct.unpack('<I', vm.mem_read(0x49cd6c, 4))[0] == 324
    return {'draw_checks': results, 'scene_y_offsets': [13, 11, 9, 7, 12, 10],
            'shared_draw_bypasses': 2, 'title': 'Unit Upgrade',
            'native_windows': verify_windows(elf)}


def verify_windows(elf):
    """Run the actual window initializers and the title draw branch."""
    vm = machine(elf, reg.UC_CPU_MIPS64_5KF)
    obj = 0x930000
    captures = []

    def stub(u, pc, size, _):
        if pc not in (0x12c170, 0x10cf38, 0x10cfa0, 0x19ebd8, 0x143480, 0x1438a0):
            return
        captures.append((pc, u.reg_read(reg.UC_MIPS_REG_A1), u.reg_read(reg.UC_MIPS_REG_A3)))
        u.reg_write(reg.UC_MIPS_REG_PC, u.reg_read(reg.UC_MIPS_REG_RA))

    vm.hook_add(UC_HOOK_CODE, stub)
    vm.mem_write(obj, bytes(0x1800))
    vm.mem_write(obj+0x1630, struct.pack('<I', 1))
    call(vm, 0x146a08, obj)
    title = next(a for pc, a, _ in captures if pc == 0x10cf38)
    assert bytes(vm.mem_read(title, len(encode('Unit Upgrade')))) == encode('Unit Upgrade')

    frames = []
    for address, width in [(0x166ed8, 120), (0x167210, 120), (0x168ee8, 120),
                           (0x1678c0, 136), (0x1691f0, 136)]:
        vm.mem_write(obj, bytes(0x1800))
        vm.mem_write(obj+0x9c, struct.pack('<I', 260))
        call(vm, address, obj)
        assert struct.unpack('<I', vm.mem_read(obj+0x1fc, 4))[0] == width
        call(vm, 0x166578, obj)
        assert captures[-1] == (0x1438a0, 260, width)
        frames.append({'initializer': hex(address), 'frame_width': width})

    vm.mem_write(obj, bytes(0x1800))
    call(vm, 0x1516a8, obj)
    call(vm, 0x151740, obj)
    assert struct.unpack('<I', vm.mem_read(obj+0x9c, 4))[0] == 268
    assert struct.unpack('<I', vm.mem_read(obj+0xa4, 4))[0] == 104

    vm.mem_write(obj, bytes(0x1800))
    call(vm, 0x14d3e8, obj)
    rows = [struct.unpack('<hhI', vm.mem_read(obj+0x198+i*8, 8)) for i in range(6)]
    assert [row[1] for row in rows] == [13, 11, 9, 7, 12, 10]
    return {'menu_frames': frames, 'counter_frame': [268, 104],
            'scene_rows': [list(row[:2]) for row in rows],
            'title_draw_pointer': hex(title)}
