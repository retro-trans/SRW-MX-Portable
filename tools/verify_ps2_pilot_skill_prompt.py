"""Exercise the native Learn Skills prompt and purchase state handlers."""

import struct

from unicorn import UC_ERR_READ_UNALIGNED, UC_HOOK_CODE, UcError
from unicorn import mips_const as r

from fix_ps2_pilot_skill_prompt import PREFIX_VA, SCRATCH_VA
from insert_text import encode
from verify_ps2_font import machine


MENU = 0x900000
SCRATCH_INPUT = 0x910001
GP = 0x920000
PP_RECORD = 0x930000
RESULT = 0x940000


def run(data, skill_id, name, pp, cost, rank=-1, *, action=None, fill=0xA5):
    vm = machine(data, r.UC_CPU_MIPS64_MIPS64R2_GENERIC)
    vm.reg_write(r.UC_MIPS_REG_S2, MENU)
    vm.reg_write(r.UC_MIPS_REG_GP, GP)
    vm.reg_write(r.UC_MIPS_REG_S7, 1)
    vm.mem_write(SCRATCH_VA - 1, bytes([fill]) * 129)
    vm.mem_write(SCRATCH_INPUT, encode(name))
    vm.mem_write(MENU + 0x74C, struct.pack('<I', 22))
    vm.mem_write(MENU + 0x758, struct.pack('<I', 0xFFFFFFFF))
    vm.mem_write(MENU + 0x7A4, struct.pack('<IIi', skill_id, cost, rank))
    vm.mem_write(MENU + 0x9E4, struct.pack('<III', pp, 0, 0))
    vm.mem_write(PP_RECORD, struct.pack('<III', pp, 0xFFFFFFFF, 0))

    lines = []
    calls = []
    last_pc = 0

    def string(address):
        raw = bytes(vm.mem_read(address, 128))
        return raw[:raw.index(0)]

    def trace(u, pc, size, _):
        nonlocal last_pc
        last_pc = pc
        if pc in (0x18D97C, 0x18D9EC):
            u.emu_stop()
            return
        a0 = u.reg_read(r.UC_MIPS_REG_A0)
        a1 = u.reg_read(r.UC_MIPS_REG_A1)
        result = 0
        if pc == 0x12F070:
            result = 1          # Confirm the selected skill.
        elif pc == 0x3325D0:
            assert a1 == skill_id
            result = skill_id
        elif pc == 0x332838:
            assert a1 == skill_id
            result = SCRATCH_INPUT
        elif pc == 0x180058:
            number = u.reg_read(r.UC_MIPS_REG_A2)
            assert number == rank + 1
            u.mem_write(a1, encode(str(number)))
        elif pc == 0x36AA10:
            # R5900 libc helpers use EE-specific instructions. Keep their
            # documented byte-string behavior while executing the callers.
            tail = string(a1)
            u.mem_write(a0 + len(string(a0)), tail + b'\0')
        elif pc == 0x151A08:
            lines.append(string(a1).decode('cp932'))
            return             # Execute the native dialog line registration.
        elif pc == 0x30C978:
            assert u.reg_read(r.UC_MIPS_REG_A2) == 22
            arg = u.reg_read(r.UC_MIPS_REG_A3)
            arguments = struct.unpack('<II', bytes(u.mem_read(arg, 8)))
            calls.append((a1, arguments))
            if a1 == 4:
                u.mem_write(PP_RECORD, struct.pack('<I', arguments[0]))
            elif a1 in (0x12, 0x13):
                u.mem_write(PP_RECORD + (4 if a1 == 0x12 else 8), struct.pack('<I', arguments[1]))
        elif pc not in (0x36A450, 0x1519D8, 0x151E88, 0x12EDB0,
                       0x12EE18, 0x143318, 0x143460, 0x143470,
                       0x143390, 0x18C5C0):
            return
        u.reg_write(r.UC_MIPS_REG_V0, result)
        u.reg_write(r.UC_MIPS_REG_PC, u.reg_read(r.UC_MIPS_REG_RA))

    vm.hook_add(UC_HOOK_CODE, trace)
    try:
        vm.emu_start(0x18D2D0, RESULT, count=3000)
    except UcError as exc:
        assert exc.errno == UC_ERR_READ_UNALIGNED
        assert last_pc == 0x18D324 and vm.reg_read(r.UC_MIPS_REG_V0) == PREFIX_VA
        return {'fault_pc': hex(last_pc), 'address': hex(PREFIX_VA)}
    assert last_pc == 0x18D97C
    state, = struct.unpack('<I', vm.mem_read(MENU + 0x9F0, 4))
    assert state == (2 if pp >= cost else 6)
    assert calls == []
    assert vm.mem_read(SCRATCH_VA - 1, 1) == bytes([fill])
    if pp >= cost:
        suffix = '' if rank < 0 else str(rank + 1)
        expected = encode('Will learn “' + name + suffix + '”.')
        assert string(SCRATCH_VA) == expected[:-1]
        assert vm.mem_read(SCRATCH_VA + len(expected), 1) == bytes([fill])
        assert lines[0] == expected[:-1].decode('cp932'), lines
        assert lines[-1] == encode('Are you sure?')[:-1].decode('cp932')
    else:
        assert lines == [encode('Not enough Pilot Points.')[:-1].decode('cp932')]
        assert vm.mem_read(SCRATCH_VA, 128) == bytes([fill]) * 128

    if action == 'yes':
        assert state == 2
        vm.emu_start(0x18D888, RESULT, count=1500)
        assert last_pc == 0x18D9EC
        assert [opcode for opcode, _ in calls] == [4, 0x12, 0x13]
        assert struct.unpack('<III', vm.mem_read(PP_RECORD, 12)) == (pp - cost, skill_id, rank + 1)
    elif action == 'no':
        assert state == 2
        vm.emu_start(0x18D960, RESULT, count=1500)
        assert last_pc == 0x18D97C
        vm.emu_start(0x18D998, RESULT, count=1500)
        assert last_pc == 0x18D9EC
        assert calls == []
        assert struct.unpack('<III', vm.mem_read(PP_RECORD, 12)) == (pp, 0xFFFFFFFF, 0)
    return {'skill': name, 'pp': pp, 'cost': cost, 'rank': rank, 'dialog_state': state,
            'action': action, 'purchase_calls': len(calls)}


def verify(baseline, target):
    proposals = [
        (24, 'Leadership', 142, 120, -1),
        (44, 'EXP Up', 215, 100, -1),
        (39, 'Attacker', 115, 100, -1),
        (39, 'Attacker', 100, 100, -1),
        (5, 'In-fight+', 99, 60, 8),
        (5, 'In-fight+', 99, 65, 9),
        (24, 'Leadership', 119, 120, -1),
    ]
    failure = run(baseline, *proposals[0])
    assert failure == {'fault_pc': '0x18d324', 'address': '0x77be4d'}
    cases = []
    for proposal in proposals:
        actions = ('yes', 'no') if proposal[2] >= proposal[3] else (None,)
        for action in actions:
            for fill in (0, 0xA5):
                cases.append(run(target, *proposal, action=action, fill=fill))
    return {'baseline_fault': failure, 'cases': cases,
            'scope': 'Native prompt and state handlers with stubbed input, audio, libc, and persistent writes.'}
