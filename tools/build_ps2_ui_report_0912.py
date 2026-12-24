"""Build PS2 v0.9.12 with checked menu and battle-HUD repairs."""
import json
import shutil
import struct
from pathlib import Path
import pycdlib
from build_ps2_dialogue import directory_position
from build_ps2_font import patch_udf,digest_file
from fix_ps2_ui_report_0912 import patch,ROOT
from fix_ps2_ui_graphics_0912 import patch as patch_graphics
from verify_ps2_ui_report_0912 import verify
from verify_ps2_dialogue_wrap import verify as verify_dialogue
import title_footer

VERSION='0.9.12'
SOURCE=ROOT/'work/output/SRWMX_PS2_EN_0.9.11.iso'
OUTPUT=ROOT/f'work/output/SRWMX_PS2_EN_{VERSION}.iso'
EXE='/SLPS_253.45;1'
WND='/DATA/WND.BIN;1'
STATIC='/DATA/STATIC.BIN;1'
SECTOR=2048


def build():
 assert not OUTPUT.exists()
 disc=pycdlib.PyCdlib();disc.open(str(SOURCE))
 resources={}
 for path in (EXE,WND,STATIC):
  with disc.open_file_from_iso(iso_path=path) as f:resources[path]=f.read()
 elf,report=patch(resources[EXE]);elf,_=title_footer.patch(elf,'PS2',VERSION)
 wnd,static,graphics=patch_graphics(resources[WND],resources[STATIC],ROOT/'work/ui/ps2'/f'ui_report_{VERSION}')
 assert len(wnd)==len(resources[WND]) and len(static)==len(resources[STATIC])
 report['native_checks']=verify(elf,report)
 prior=json.loads((ROOT/'work/output/ps2_dialogue_wrap_0.9.10_verification.json').read_text(encoding='utf8'))
 report['dialogue_checks']=verify_dialogue(elf,prior)
 report['graphics']=graphics
 exe_record=disc.get_record(iso_path=EXE);sector=exe_record.extent_location();previous_last=sector+(exe_record.data_length+SECTOR-1)//SECTOR
 assert previous_last==SOURCE.stat().st_size//SECTOR-1
 assert previous_last in [a.extent_location() for a in disc.udf_anchors]
 directory=directory_position(disc,SOURCE,EXE)
 staging=OUTPUT.with_suffix('.partial')
 if not staging.exists():
  print('Native menu and dialogue checks passed; all 16 forecast badges fit their original textures. Writing ISO.',flush=True)
  shutil.copyfile(SOURCE,staging)
  with staging.open('r+b') as f:
   for path,content in [(WND,wnd),(STATIC,static)]:
    f.seek(disc.get_record(iso_path=path).extent_location()*SECTOR);f.write(content)
   f.seek(sector*SECTOR);f.write(elf);f.write(bytes(-len(elf)%SECTOR));last=f.tell()//SECTOR
   f.write(bytes(SECTOR));total=last+1;f.truncate(total*SECTOR)
   assert total*SECTOR<=4700372992
   f.seek(directory+10);f.write(struct.pack('<I',len(elf))+struct.pack('>I',len(elf)))
   descriptor=16
   while True:
    f.seek(descriptor*SECTOR);head=f.read(7);assert head[1:6]==b'CD001'
    if head[0]==255:break
    if head[0] in (1,2):
     f.seek(descriptor*SECTOR+80);f.write(struct.pack('<I',total)+struct.pack('>I',total))
    descriptor+=1
   patch_udf(disc,f,sector,len(elf),last)
 else:
  print('Checking staged ISO against the regenerated resources.',flush=True)
 check=pycdlib.PyCdlib();check.open(str(staging))
 for kind,paths in [('iso_path',[EXE,WND,STATIC]),('udf_path',['/SLPS_253.45','/data/WND.BIN','/data/STATIC.BIN'])]:
  for path,expected in zip(paths,[elf,wnd,static]):
   with check.open_file_from_iso(**{kind:path}) as f:assert f.read()==expected
 for root,_,names in disc.walk(iso_path='/'):
  for name in names:
   path=root.rstrip('/')+'/'+name
   if path==EXE:continue
   a=disc.get_record(iso_path=path);b=check.get_record(iso_path=path)
   assert (a.extent_location(),a.data_length)==(b.extent_location(),b.data_length),path
 check.close();disc.close()
 report.update(version=VERSION,source_version='0.9.11',target_sha256=digest_file(staging),bytes=staging.stat().st_size,
               footer=title_footer.verify_iso(staging,'PS2',VERSION),playtest='pending')
 staging.rename(OUTPUT)
 (ROOT/f'work/output/ps2_ui_report_{VERSION}_verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 print(OUTPUT,report['target_sha256'],flush=True)


if __name__=='__main__':build()
