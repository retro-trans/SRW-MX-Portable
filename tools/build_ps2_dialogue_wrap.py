"""Build local PS2 0.9.10 with per-page dialogue wrapping and horizontal fit."""
import json
import shutil
import struct
from pathlib import Path

import pycdlib
from build_ps2_dialogue import directory_position
from build_ps2_font import patch_udf, digest_file
from fix_ps2_dialogue_wrap import patch,ROOT
from verify_ps2_dialogue_wrap import verify
import title_footer

SOURCE=ROOT/'work/output/SRWMX_PS2_EN_0.9.9.iso'
VERSION='0.9.10'
OUTPUT=ROOT/f'work/output/SRWMX_PS2_EN_{VERSION}.iso'
EXE='/SLPS_253.45;1'
SECTOR=2048


def build():
    assert not OUTPUT.exists()
    previous=json.loads((ROOT/'work/output/ps2_ui_report_0.9.9_verification.json').read_text(encoding='utf8'))
    assert digest_file(SOURCE)==previous['target_sha256']
    disc=pycdlib.PyCdlib();disc.open(str(SOURCE))
    with disc.open_file_from_iso(iso_path=EXE) as f:old=f.read()
    elf,report=patch(old)
    elf,_=title_footer.patch(elf,'PS2',VERSION)
    report['native_cases']=verify(elf,report)
    report['glyph_vertices_verified']=True
    pos=directory_position(disc,SOURCE,EXE)
    # Relocate only the small executable, retaining all resource sectors.
    staging=OUTPUT.with_suffix('.partial')
    assert not staging.exists()
    print('Native dialogue and actual Latin glyph vertex checks passed. Creating ISO.',flush=True)
    shutil.copyfile(SOURCE,staging)
    with staging.open('r+b') as f:
        f.seek(0,2);sector=f.tell()//SECTOR
        f.write(elf);f.write(bytes(-len(elf)%SECTOR));last=f.tell()//SECTOR
        f.write(bytes(SECTOR));total=last+1
        assert total*SECTOR<=4700372992
        f.seek(pos+2);f.write(struct.pack('<I',sector)+struct.pack('>I',sector))
        f.seek(pos+10);f.write(struct.pack('<I',len(elf))+struct.pack('>I',len(elf)))
        descriptor=16
        while True:
            f.seek(descriptor*SECTOR);head=f.read(7);assert head[1:6]==b'CD001'
            if head[0]==255:break
            if head[0] in (1,2):
                f.seek(descriptor*SECTOR+80);f.write(struct.pack('<I',total)+struct.pack('>I',total))
            descriptor+=1
        patch_udf(disc,f,sector,len(elf),last)
    check=pycdlib.PyCdlib();check.open(str(staging))
    for kind,name in [('iso_path',EXE),('udf_path','/SLPS_253.45')]:
        with check.open_file_from_iso(**{kind:name}) as f:assert f.read()==elf
    # All unrelated files keep their locations and sizes.
    for root,_,names in disc.walk(iso_path='/'):
        for name in names:
            path=root.rstrip('/')+'/'+name
            if path==EXE:continue
            a=disc.get_record(iso_path=path);b=check.get_record(iso_path=path)
            assert (a.extent_location(),a.data_length)==(b.extent_location(),b.data_length),path
    check.close();disc.close()
    report.update(version=VERSION,source_version='0.9.9',target_sha256=digest_file(staging),
                  bytes=staging.stat().st_size,footer=title_footer.verify_iso(staging,'PS2',VERSION),
                  map_resources_unchanged=True,playtest='pending')
    staging.rename(OUTPUT)
    evidence=ROOT/f'work/output/ps2_dialogue_wrap_{VERSION}_verification.json'
    evidence.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(OUTPUT,report['target_sha256'],flush=True)


if __name__=='__main__':build()
