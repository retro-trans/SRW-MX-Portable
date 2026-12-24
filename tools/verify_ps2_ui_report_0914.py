"""Exercise PS2 training draw hooks and the full Parts removal copy."""
import json
import struct

from unicorn import UC_HOOK_CODE, mips_const as reg
from insert_text import encode
from verify_ps2_font import machine
from verify_ps2_screen_layout import call
from verify_ps2_ui_report_0913 import verify as verify_previous
from fix_ps2_ui_report_0914 import ROOT, DRAW, MEASURE, DESCRIPTION_TABLE, DESCRIPTION_WIDTH


def verify(elf, report):
    vm = machine(elf, reg.UC_CPU_MIPS64_5KF)
    ctx, ptr, obj = 0x900000, 0x910000, 0x930000
    font = struct.pack('<2f', 24, 24)+bytes(0x4c)
    vm.mem_write(ctx, font)
    origin = 20
    vm.mem_write(obj+0x9c, struct.pack('<I', origin))
    out = []

    def hook(u, pc, size, _):
        if pc == DRAW:
            a0, a1, x, y = [u.reg_read(k) for k in
                            (reg.UC_MIPS_REG_A0, reg.UC_MIPS_REG_A1,
                             reg.UC_MIPS_REG_A2, reg.UC_MIPS_REG_A3)]
            out.append((bytes(u.mem_read(a1, 128)).split(b'\0')[0],
                        x, y, bytes(u.mem_read(a0, 0x54))))
            u.reg_write(reg.UC_MIPS_REG_PC, u.reg_read(reg.UC_MIPS_REG_RA))

    vm.hook_add(UC_HOOK_CODE, hook)

    def width(raw, context=font):
        vm.mem_write(ctx, context)
        vm.mem_write(ptr, raw+b'\0')
        call(vm, MEASURE, ctx, ptr)
        return vm.reg_read(reg.UC_MIPS_REG_V0)

    def draw(site, text, s6=0, fp=0):
        vm.mem_write(ctx, font)
        vm.mem_write(ptr, encode(text))
        for register, value in [(reg.UC_MIPS_REG_S2, obj),
                                (reg.UC_MIPS_REG_S6, s6), (reg.UC_MIPS_REG_FP, fp)]:
            vm.reg_write(register, value)
        call(vm, int(report['hooks'][hex(site)], 16), ctx, ptr, 200, 64)
        assert bytes(vm.mem_read(ctx, len(font))) == font
        return out[-1]

    max_width = 0
    for row in range(104):
        address, = struct.unpack('<I', vm.mem_read(DESCRIPTION_TABLE+4*row, 4))
        call(vm, MEASURE, ctx, address)
        pixels = vm.reg_read(reg.UC_MIPS_REG_V0)
        assert 0 <= pixels <= DESCRIPTION_WIDTH, (row//2, row%2, pixels)
        max_width = max(max_width, pixels)

    fields = []
    for site, shift, fp, left, right, values in [
        (0x18a3b8, 0x160, 0, 325, 400, ('0', '9999')),
        (0x18a3b8, 0x208, 0, 514, 574, ('64', '9999')),
        (0x18a56c, 0x150, 0, 310, 366, ('166', '---', '9999')),
        (0x18a56c, 0x208, 0, 514, 574, ('0', '64', '9999')),
        (0x18c3e4, 0, 0x106, 276, 328, ('0', '9999')),
    ]:
        for value in values:
            raw, x, y, context = draw(site, '  '+value, shift, fp)
            pixels = width(raw, context)
            assert raw == encode(value)[:-1] and y == 64
            assert x-origin >= left and x+pixels-origin == right
            fields.append({'site': hex(site), 'value': value, 'left': x-origin, 'right': right})
    for value in ('±0', '+16', '+100', '+999'):
        raw, x, y, context = draw(0x18a56c, '  '+value, 0x182)
        pixels = width(raw, context)
        assert raw == encode(value)[:-1] and y == 64
        assert abs(x-origin+pixels/2-407) <= 1
        assert 380 < x-origin <= x-origin+pixels < 434
    for site, budget, fp, names in [
        (0x18bed8, 148, 0xb7, ('Shield Defense Lv10', 'Support Def Lv9', 'Fortune')),
        (0x18c154, 180, 0, ('Competitive Spirit+', 'Shield Defense+10', 'Guard')),
    ]:
        for name in names:
            raw, x, y, context = draw(site, name, fp=fp)
            assert raw == encode(name)[:-1] and (x, y) == (200, 64)
            assert context[4:8] == font[4:8] and width(raw, context) <= budget
    assert draw(0x18bed8, '*', fp=0xa9)[1:] == (200, 64, font)

    # Run the actual copy with poison bytes in the destination to detect a
    # missing terminator or an overwrite past the translated label.
    stack = vm.reg_read(reg.UC_MIPS_REG_SP)
    vm.mem_write(stack+0x90, b'\xa5'*16)
    vm.emu_start(0x1907c4, 0x190888, count=128)
    assert vm.reg_read(reg.UC_MIPS_REG_PC) == 0x190888
    removal = encode('Remove')
    assert bytes(vm.mem_read(stack+0x90, 16)) == removal.ljust(16, b'\xa5')
    assert all(bytes(vm.mem_read(addr, 16)) == encode('Upgrade').ljust(16, b'\0')
               for addr in (0x491488, 0x49ae70))
    previous = json.loads((ROOT/'work/output/ps2_ui_report_0.9.13_verification.json').read_text(encoding='utf8'))
    return {'description_lines_checked': 104, 'description_max_width': max_width,
            'alignment_checks': fields, 'parts_remove_copy_bytes': len(removal),
            'previous_ui_checks': verify_previous(elf, previous)}
