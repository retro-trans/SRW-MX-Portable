"""Build and verify the local PS2 scenario 29/30 deployment-order fix."""

import hashlib
import io
import json
from pathlib import Path
import struct
import unicodedata

import pycdlib
from unicorn import UC_HOOK_CODE, mips_const as reg

from build_ps2_dialogue import directory_position
from build_ps2_font import digest_file, write_udf_record
import play_order
from port_ps2_stage30 import STORY_DEPLOYMENTS
import title_footer
from verify_ps2_stage30_transition import CAMPAIGN, CMD, SCRIPT, call, cstr, fixture, opcode, state


ROOT = Path(__file__).resolve().parents[1]
SOURCE_VERSION = '0.9.7'
VERSION = '0.9.8'
OUTPUT = ROOT / f'work/output/SRWMX_PS2_EN_{VERSION}_aqua_stage_order_test.iso'
EVIDENCE = ROOT / f'work/output/ps2_aqua_stage_order_{VERSION}_verification.json'
EXE_PATH = '/SLPS_253.45;1'
MAP_PATH = '/DATA/MAP.BIN;1'
STAGE_PATH = '/DATA/STAGE.BIN;1'
DEPLOYMENT_TABLE = 0x380f98
MAP_SECTION_TABLE = 0x37e438
FIRST_INDEX = 150
SECTOR = 2048


def read_at(stream, offset, size):
    stream.seek(offset)
    data = stream.read(size)
    assert len(data) == size
    return data


def deployment_window(executable):
    map_base = struct.unpack_from('<I', executable, MAP_SECTION_TABLE + 9*4)[0]
    offsets = struct.unpack_from('<4I', executable, DEPLOYMENT_TABLE + FIRST_INDEX*4)
    return (map_base + offsets[0])*SECTOR, offsets


def scene_name(deployment):
    assert deployment[:4] == b'UNTD'
    return deployment[24:32].split(b'\0')[0].decode('ascii')


def repair(executable, deployment, offsets):
    split = [(sector - offsets[0])*SECTOR for sector in offsets]
    wrong_30, alternate, wrong_29 = (deployment[a:b] for a, b in zip(split, split[1:]))
    assert len(deployment) == split[-1]
    assert (scene_name(wrong_30), scene_name(wrong_29)) == ('s0560', 's0570')
    assert alternate[:4] == b'UNTD' and struct.unpack_from('<I', alternate, 4)[0] == 800
    assert struct.unpack_from('<I', alternate, 40)[0] == 0

    # Keep each campaign location, title and group intact. Correct the two
    # groups' deployment records and the two sector boundaries between them.
    group_11 = offsets[0] + len(wrong_29)//SECTOR
    group_12 = group_11 + len(alternate)//SECTOR
    out = bytearray(executable)
    struct.pack_into('<2I', out, DEPLOYMENT_TABLE + (FIRST_INDEX+1)*4, group_11, group_12)
    return bytes(out), wrong_29 + alternate + wrong_30


def native_order(executable, stage, map_start, deployment):
    result = []
    for number, group, _, _ in STORY_DEPLOYMENTS:
        mask = (1 << (number-24)) - 1
        previous_group = 8 if number == 29 else 12
        vm, _ = fixture(executable, stage, 0, mask, group=previous_group)
        assert call(vm, 0x347590, CAMPAIGN) == number-23
        location = number-24
        title = cstr(vm, call(vm, 0x3473d0, CAMPAIGN, location)).decode('cp932')
        assert call(vm, 0x346e90, CAMPAIGN, location) == group
        call(vm, 0x346f88, CAMPAIGN, location)
        active_group = struct.unpack('<I', vm.mem_read(CAMPAIGN+0x3ac, 4))[0]
        assert active_group == group

        def read_disc(machine, pc, size, unused):
            if pc != 0x1a02e0:
                return
            assert cstr(machine, machine.reg_read(reg.UC_MIPS_REG_A1)) == b'\\DATA\\MAP.BIN;1'
            start = machine.reg_read(reg.UC_MIPS_REG_A3)*SECTOR - map_start
            length = machine.reg_read(reg.UC_MIPS_REG_T0)
            assert 0 <= start < start + length <= len(deployment)
            raw = deployment[start:start+length]
            machine.mem_write(machine.reg_read(reg.UC_MIPS_REG_A2), raw)
            machine.reg_write(reg.UC_MIPS_REG_V0, 1)
            machine.reg_write(reg.UC_MIPS_REG_PC, machine.reg_read(reg.UC_MIPS_REG_RA))

        vm.hook_add(UC_HOOK_CODE, read_disc)
        destination = 0x890000
        assert call(vm, 0x3393b0, CAMPAIGN, destination, 7, active_group) == 1
        raw = bytes(vm.mem_read(destination, 44))
        result.append(dict(number=number, title=unicodedata.normalize('NFKC', title),
                           group=group, scene=scene_name(raw), units=struct.unpack_from('<I', raw, 40)[0]))
    return result


def verify_endings(executable, stage, map_stream, metadata):
    stage_port = metadata['stage30']
    font = metadata['font']
    offset = int(font['segment_offset'], 16) + int(stage_port['script_sector_table_va'], 16)
    offset -= int(font['segment_va'], 16)
    sectors = struct.unpack_from('<204I', executable, offset)
    base = struct.unpack_from('<I', executable, MAP_SECTION_TABLE + 10*4)[0]

    def commands(name):
        index = next(scene['index'] for scene in stage_port['scenes'] if scene['scene'] == name)
        raw = read_at(map_stream, (base+sectors[index])*SECTOR, (sectors[index+1]-sectors[index])*SECTOR)
        return play_order.load(raw, 0)

    for scene, child in [('s0560', 'i056a'), ('s0570', 'i057a')]:
        ops, strings = commands(scene)
        assert [strings[op[1]] for op in ops if op[0] == 109][-1] == child
    dragoon, _ = commands('s0560')
    upgrade, _ = commands('s0570')
    assert any(op[:5] == (40, 0, 156, 315, 0) for op in dragoon)
    for variant, unit, pilot in [(431, 141, 328), (432, 144, 334)]:
        assert any(op[:5] == (29, 3, variant, pilot, -1) for op in upgrade)
        assert any(op[:5] == (40, 1, unit, 315, 0) for op in upgrade)

    end29 = [op[0] for op in commands('i056a')[0]]
    closing30, _ = commands('i057a')
    end30 = [op[0] for op in closing30]
    assert 112 not in end29 and end29[-3:] == [108, 93, 127]
    assert end30[-4:] == [112, 108, 93, 127]
    routes = []
    for route, expected in [(0, 8), (1, 9)]:
        vm, events = fixture(executable, stage, route, 63, group=12)
        opcode(vm, 108)
        assert state(vm) == dict(scene=5, chapter=7, mask=63) and events == [0x13c]
        vm, events = fixture(executable, stage, 1-route, 127, group=10)
        choice = next(op for op in closing30 if op[:3] == (111, 6, route))
        vm.mem_write(CMD, struct.pack('<12i', *choice))
        assert call(vm, 0x300710, SCRIPT, CMD) == 2
        assert bytes(vm.mem_read(CAMPAIGN+0x12, 1)) == bytes((route,))
        for op in end30[-4:-2]:
            opcode(vm, op)
        assert state(vm) == dict(scene=6, chapter=expected, mask=0) and events == [0x13c]
        routes.append(dict(route='Earth' if route else 'Space', next_chapter_index=expected))
    return routes


def build():
    source = ROOT / f'work/output/SRWMX_PS2_EN_{SOURCE_VERSION}_screen_layout_test.iso'
    manifest = json.loads((ROOT / f'work/output/release-v{SOURCE_VERSION}/BUILD-MANIFEST.json').read_text())
    published = next(p for p in manifest['patches'] if p['platform'] == 'PS2' and p['source_version'] == 'original')
    metadata = json.loads((ROOT / 'work/output/ps2_font_0.9.0_verification.json').read_text(encoding='utf8'))
    staging = OUTPUT.with_suffix('.partial')
    assert not OUTPUT.exists() and not EVIDENCE.exists(), 'Preserve existing build artifacts'
    assert source.stat().st_size == published['target_bytes']
    disc = pycdlib.PyCdlib()
    disc.open(str(source))
    try:
        with disc.open_file_from_iso(iso_path=EXE_PATH) as stream:
            original = stream.read()
        with disc.open_file_from_iso(iso_path=STAGE_PATH) as stream:
            stage = stream.read()
        start, offsets = deployment_window(original)
        with disc.open_file_from_iso(iso_path=MAP_PATH) as stream:
            deployments = read_at(stream, start, (offsets[-1]-offsets[0])*SECTOR)
            corrected, reordered = repair(original, deployments, offsets)
            corrected, footer = title_footer.patch(corrected, 'PS2', VERSION)
            routes = verify_endings(corrected, stage, stream, metadata)
        before = native_order(original, stage, start, deployments)
        after = native_order(corrected, stage, start, reordered)
        assert [row['scene'] for row in before] == ['s0570', 's0560']
        assert [(row['number'], row['group'], row['scene'], row['units']) for row in after] == list(STORY_DEPLOYMENTS)
        assert [row['title'] for row in before] == [row['title'] for row in after]

        exe_position = disc.get_record(iso_path=EXE_PATH).extent_location()*SECTOR
        map_position = disc.get_record(iso_path=MAP_PATH).extent_location()*SECTOR
        assert (len(corrected)+SECTOR-1)//SECTOR == (len(original)+SECTOR-1)//SECTOR
        edits = [(exe_position, corrected), (map_position+start, reordered)]
        if len(corrected) != len(original):
            dir_position = directory_position(disc, source, EXE_PATH)
            edits.append((dir_position+10, struct.pack('<I', len(corrected)) + struct.pack('>I', len(corrected))))
            udf_entry = disc.get_record(udf_path='/SLPS_253.45')
            udf_position = udf_entry.extent_location()*SECTOR
            udf_entry.set_data_length(len(corrected))
            udf_entry.log_block_recorded = (len(corrected)+SECTOR-1)//SECTOR
            with source.open('rb') as stream:
                header = io.BytesIO(read_at(stream, 0, udf_position+SECTOR))
                assert read_at(stream, exe_position+len(original), len(corrected)-len(original)) == bytes(len(corrected)-len(original))
            write_udf_record(header, udf_entry)
            edits.append((udf_position, header.getvalue()[udf_position:]))
    finally:
        disc.close()

    source_hash = hashlib.sha256()
    target_hash = hashlib.sha256()
    offset = 0
    staged = staging.exists()
    print('Native stage order and both route endings verified.', flush=True)
    print('Checking staged test ISO.' if staged else 'Writing test ISO.', flush=True)
    with source.open('rb') as src, staging.open('rb' if staged else 'xb') as dst:
        for raw in iter(lambda: src.read(8*1024*1024), b''):
            source_hash.update(raw)
            chunk = bytearray(raw)
            for position, data in edits:
                begin = max(position, offset)
                end = min(position+len(data), offset+len(chunk))
                if begin < end:
                    chunk[begin-offset:end-offset] = data[begin-position:end-position]
            target_hash.update(chunk)
            if staged:
                assert dst.read(len(chunk)) == chunk, 'Staged ISO differs from the expected output'
            else:
                dst.write(chunk)
            offset += len(chunk)
    assert source_hash.hexdigest() == published['target_sha256']
    assert offset == published['target_bytes'] == staging.stat().st_size
    if not staged:
        assert digest_file(staging) == target_hash.hexdigest()

    check = pycdlib.PyCdlib()
    check.open(str(staging))
    try:
        for path, entries in [('iso_path', (EXE_PATH, MAP_PATH)), ('udf_path', ('/SLPS_253.45', '/data/map.bin'))]:
            with check.open_file_from_iso(**{path: entries[0]}) as stream:
                assert stream.read() == corrected
            with check.open_file_from_iso(**{path: entries[1]}) as stream:
                assert read_at(stream, start, len(reordered)) == reordered
    finally:
        check.close()
    verified_footer = title_footer.verify_iso(staging, 'PS2', VERSION)
    staging.rename(OUTPUT)
    report = dict(version=VERSION, source_version=SOURCE_VERSION, source_sha256=source_hash.hexdigest(),
                  target_sha256=target_hash.hexdigest(), bytes=offset, output=OUTPUT.relative_to(ROOT).as_posix(),
                  native_before=before, native_after=after, native_ending_routes=routes,
                  footer=verified_footer, changed_footer_ranges=footer['byte_ranges'],
                  full_battle_playthrough='pending', existing_affected_save='untested', github_release=False)
    EVIDENCE.write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n', encoding='utf8')
    print(OUTPUT, target_hash.hexdigest(), flush=True)


if __name__ == '__main__':
    build()
