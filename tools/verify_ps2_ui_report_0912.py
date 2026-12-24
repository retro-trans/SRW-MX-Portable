"""Execute revised PS2 menu hooks, numeric alignment and System help constructor."""
import struct
from unicorn import UC_HOOK_CODE,mips_const as reg
from insert_text import encode
from verify_ps2_font import machine
from verify_ps2_screen_layout import call
from fix_ps2_ui_report_0912 import HELP,DRAW,MEASURE


def verify(elf,report):
 vm=machine(elf,reg.UC_CPU_MIPS64_5KF);ctx=0x900000;ptr=0x910000;obj=0x930000
 font=struct.pack('<2f',24,24)+bytes(0x4c);vm.mem_write(ctx,font);out=[]
 def hook(u,pc,size,_):
  if pc!=DRAW:return
  a0,a1,a2,a3=[u.reg_read(k) for k in [reg.UC_MIPS_REG_A0,reg.UC_MIPS_REG_A1,reg.UC_MIPS_REG_A2,reg.UC_MIPS_REG_A3]]
  out.append((bytes(u.mem_read(a1,128)).split(b'\0')[0],a2,a3,bytes(u.mem_read(a0,0x54))))
  u.reg_write(reg.UC_MIPS_REG_PC,u.reg_read(reg.UC_MIPS_REG_RA))
 vm.hook_add(UC_HOOK_CODE,hook)
 def dest(site):return int(report['hooks'][hex(site)],16)
 def measure(raw,context):
  vm.mem_write(ctx,context);vm.mem_write(ptr,raw+b'\0');call(vm,MEASURE,ctx,ptr);return vm.reg_read(reg.UC_MIPS_REG_V0)
 tests=[]
 for site,label in [(0x115938,'Mobility'),(0x115c3c,'Mobility'),(0x115988,'Armor'),(0x115c8c,'Armor'),(0x117c8c,'None'),(0x117dbc,'None')]:
  vm.mem_write(ctx,font);call(vm,dest(site),ctx,ptr,100,64);raw,x,y,actual=out[-1]
  assert raw==encode(label)[:-1] and (x,y)==(100,64) and bytes(vm.mem_read(ctx,0x54))==font
  width=measure(raw,actual);assert width<=72,(label,width);tests.append({'site':hex(site),'label':label,'width':width})
 # Both search categories share the same centering call, which now returns
 # the real integer renderer advance instead of a 14px-per-letter estimate.
 for name in ['Gunfight Lv','Shield Defense Lv','Support Atk Lv','Fortune','Distortion Field','AT Field']:
  vm.mem_write(ctx,font);vm.mem_write(ptr,encode(name));vm.reg_write(reg.UC_MIPS_REG_S5,ctx);call(vm,dest(0x18ee68),obj,ptr);actual=vm.reg_read(reg.UC_MIPS_REG_V0);expected=measure(encode(name)[:-1],font);assert actual==expected
  tests.append({'search_name':name,'width':actual,'center':314})
 for site,r,required,current,delta in [(0x172ba4,reg.UC_MIPS_REG_S2,128,174,26),(0x17447c,reg.UC_MIPS_REG_S0,140,184,24)]:
  for selected in [required,current]:
   for number in ['  5',' 10','100','124','999','1234']:
    vm.mem_write(ctx,font);vm.mem_write(ptr,encode(number));vm.reg_write(r,selected);call(vm,dest(site),ctx,ptr,100,64);raw,x,y,actual=out[-1]
    assert raw==encode(number.strip())[:-1] and y==64 and bytes(vm.mem_read(ctx,0x54))==font
    width=measure(raw,actual);assert width<=40,(number,width)
    if selected==required:assert x+width==100+delta,(number,x,width)
    else:assert abs(x+width/2-115)<=1,(number,x,width)
    tests.append({'site':hex(site),'field':'requirement' if selected==required else 'current','value':number.strip(),'width':width,'x':x})
 # The real System constructor must populate every translated help pointer.
 vm.mem_write(obj,bytes(0x400));call(vm,0x154638,obj)
 actual=set(struct.unpack('<36I',vm.mem_read(obj+0x220,36*4)))
 for _,_,_,text in HELP:
  expected=report['labels'][text];assert expected in actual,(text,hex(expected))
  assert measure(encode(text)[:-1],font)<=350
 return {'draw_checks':tests,'system_help_rows':len(HELP),'system_help_max_width':max(measure(encode(text)[:-1],font) for _,_,_,text in HELP)}
