"""Build PS2 v0.9.13 from v0.9.12, preserving the ISO's existing file extents."""
import json
import shutil
import struct

import pycdlib
import title_footer
from build_ps2_dialogue import directory_position
from build_ps2_font import patch_udf, digest_file
from fix_ps2_ui_report_0913 import patch, ROOT
from verify_ps2_ui_report_0913 import verify
from verify_ps2_ui_report_0912 import verify as verify_previous
from verify_ps2_dialogue_wrap import verify as verify_dialogue

VERSION = '0.9.13'
EXE = '/SLPS_253.45;1'
SECTOR = 2048


def build(version=VERSION, source_version='0.9.12', patch_elf=patch, verify_elf=verify):
    source = ROOT/f'work/output/SRWMX_PS2_EN_{source_version}.iso'
    output = ROOT/f'work/output/SRWMX_PS2_EN_{version}.iso'
    assert not output.exists()
    disc = pycdlib.PyCdlib()
    disc.open(str(source))
    with disc.open_file_from_iso(iso_path=EXE) as f:
        elf, report = patch_elf(f.read())
    elf, _ = title_footer.patch(elf, 'PS2', version)
    report['native_checks'] = verify_elf(elf, report)
    previous = json.loads((ROOT/'work/output/ps2_ui_report_0.9.12_verification.json').read_text(encoding='utf8'))
    dialogue = json.loads((ROOT/'work/output/ps2_dialogue_wrap_0.9.10_verification.json').read_text(encoding='utf8'))
    report['previous_menu_checks'] = verify_previous(elf, previous)
    report['dialogue_checks'] = verify_dialogue(elf, dialogue)
    record = disc.get_record(iso_path=EXE)
    sector = record.extent_location()
    previous_last = sector + (record.data_length+SECTOR-1)//SECTOR
    assert previous_last == source.stat().st_size//SECTOR-1
    assert previous_last in [a.extent_location() for a in disc.udf_anchors]
    directory = directory_position(disc, source, EXE)
    staging = output.with_suffix('.partial')
    if not staging.exists():
        print('Native alignment checks passed. Writing the local PS2 test ISO.', flush=True)
        shutil.copyfile(source, staging)
        with staging.open('r+b') as f:
            f.seek(sector*SECTOR)
            f.write(elf)
            f.write(bytes(-len(elf) % SECTOR))
            last = f.tell()//SECTOR
            f.write(bytes(SECTOR))
            total = last+1
            f.truncate(total*SECTOR)
            assert total*SECTOR <= 4700372992
            f.seek(directory+10)
            f.write(struct.pack('<I', len(elf))+struct.pack('>I', len(elf)))
            descriptor = 16
            while True:
                f.seek(descriptor*SECTOR)
                head = f.read(7)
                assert head[1:6] == b'CD001'
                if head[0] == 255:
                    break
                if head[0] in (1, 2):
                    f.seek(descriptor*SECTOR+80)
                    f.write(struct.pack('<I', total)+struct.pack('>I', total))
                descriptor += 1
            patch_udf(disc, f, sector, len(elf), last)
    check = pycdlib.PyCdlib()
    check.open(str(staging))
    for kind, path in [('iso_path', EXE), ('udf_path', '/SLPS_253.45')]:
        with check.open_file_from_iso(**{kind: path}) as f:
            assert f.read() == elf
    for root, _, names in disc.walk(iso_path='/'):
        for name in names:
            path = root.rstrip('/')+'/'+name
            if path == EXE:
                continue
            a = disc.get_record(iso_path=path)
            b = check.get_record(iso_path=path)
            assert (a.extent_location(), a.data_length) == (b.extent_location(), b.data_length), path
    check.close()
    disc.close()
    report.update(version=version, source_version=source_version,
                  target_sha256=digest_file(staging), bytes=staging.stat().st_size,
                  footer=title_footer.verify_iso(staging, 'PS2', version), playtest='pending')
    staging.rename(output)
    (ROOT/f'work/output/ps2_ui_report_{version}_verification.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf8')
    print(output, report['target_sha256'], flush=True)


if __name__ == '__main__':
    build()
