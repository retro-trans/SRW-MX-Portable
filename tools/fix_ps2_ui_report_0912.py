"""Correct remaining PS2 menu labels, search alignment, forecast and weapon fields."""
import json
import struct
from pathlib import Path
import keystone
from insert_text import encode
from ps2_translation_native import extend,sha
from fix_ps2_library import file_offset

ROOT=Path(__file__).resolve().parents[1]
DRAW=0x130610
MEASURE=0x1319c0
# The System constructor stores the two help-line pointers for each setting.
# Each entry is the original address and its exact LUI/ADDIU pair.
HELP=[
 (0x492b48,0x154698,0x1546e0,'Outputs sound in stereo.'),
 (0x492b68,0x15469c,0x1546e4,'Outputs sound in mono.'),
 (0x492b88,0x1546a0,0x1546e8,'Battle scenes use each unit\'s'),
 (0x492ba8,0x1546a4,0x1546ec,'individual BGM setting.'),
 (0x492bc0,0x1546a8,0x1546f0,'Battle scenes use the unit\'s BGM.'),
 (0x492be0,0x15468c,0x1546d4,''),
 (0x492bf0,0x154648,0x154650,'Battle scenes use the pilot\'s BGM.'),
 (0x492c18,0x1546ac,0x1546f4,'Keeps the BGM after battle scenes.'),
 (0x492c40,0x1546b0,0x1546f8,''),
 (0x492c50,0x1546b4,0x1546fc,'Returns to the default BGM'),
 (0x492c78,0x1546b8,0x154700,'after battle scenes.'),
 (0x492c90,0x1546bc,0x154704,'Controller vibrates during'),
 (0x492ca0,0x15465c,0x154708,'events and similar situations.'),
 (0x492cc8,0x154664,0x15470c,'Controller vibration is disabled.'),
 (0x492d40,0x15467c,0x154718,'Units flash between their own'),
 (0x492d68,0x154684,0x15471c,'and their side\'s colors.'),
 (0x492d80,0x1546c0,0x154720,'Cursor follows the screen\'s'),
 (0x492da0,0x1546c4,0x1546d0,'up/down/left/right directions.'),
 (0x492db0,0x1546c8,0x154724,'Cursor follows the map grid.'),
 (0x492dd0,0x1546cc,0x154728,'Rotate the view in 90-degree steps.'),
 (0x492df8,0x154798,0x1547a0,''),
 (0x492e08,0x154790,0x1547a8,'Rotate the view freely.'),
 (0x492e30,0x15463c,0x154644,''),
]


def patch(source):
 meta=json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text())
 _,offset,va,_,size,*_=struct.unpack_from('<8I',source,148);assert offset+size==len(source)
 meta.update(segment_offset=hex(offset),segment_va=hex(va),segment_bytes=size,target_sha256=sha(source))
 start=(va+size+15)&~15;payload=bytearray();changes=[];labels={};hooks={}
 def string(text):
  if text not in labels:
   labels[text]=start+len(payload);payload.extend(encode(text))
  return labels[text]
 for text in ['Mobility','Armor','None','So',*(row[3] for row in HELP)]:string(text)
 payload.extend(bytes(-len(payload)%16));ks=keystone.Ks(keystone.KS_ARCH_MIPS,keystone.KS_MODE_MIPS64|keystone.KS_MODE_LITTLE_ENDIAN)
 def code(asm):
  address=start+len(payload);payload.extend(bytes(ks.asm('.set noreorder\n.option pic0\n'+asm,address)[0]));return address
 def load(r,address):
  return f'lui {r},{address>>16}\nori {r},{r},{address&65535}'
 def label_stub(text,fit=False):
  if not fit:return code(load('$a1',labels[text])+f'\nj {DRAW}\nnop')
  # The adjacent numeric column leaves 72 pixels for Mobility. Scale the
  # label only if required, and restore the shared context after the call.
  return code(load('$a1',labels[text])+f'''
   addiu $sp,$sp,-48
   sd $ra,40($sp)
   sd $a0,0($sp)
   lw $24,0($a0)
   sw $24,8($sp)
   lw $24,4($a0)
   sw $24,12($sp)
   lui $24,0x41b0
   sw $24,0($a0)
   sw $24,4($a0)
   jal {DRAW}
   nop
   ld $a0,0($sp)
   lw $24,8($sp)
   sw $24,0($a0)
   lw $24,12($sp)
   sw $24,4($a0)
   ld $ra,40($sp)
   jr $ra
   addiu $sp,$sp,48
  ''')
 mobility=label_stub('Mobility',True);armor=label_stub('Armor');none=label_stub('None')
 center=code(f'move $a0,$s5\nj {MEASURE}\nnop')
 # At these sites the native x coordinate is derived from the requirement
 # or available amount column. Right-align requirements before the opening
 # bracket and center available amounts in the bracketed field.
 def number_stub(register,required,current,right_delta,center_delta):
  return code(f'''
   addiu $24,$zero,{required}
   beq {register},$24,required_field
   nop
   addiu $24,$zero,{current}
   bne {register},$24,bypass
   nop
   b field
   addiu $24,$zero,1
  required_field:
   move $24,$zero
  field:
   addiu $sp,$sp,-64
   sd $ra,56($sp)
   sd $a0,0($sp)
   sw $a2,16($sp)
   sw $a3,20($sp)
   sw $8,24($sp)
   sw $24,28($sp)
  trim:
   lbu $24,0($a1)
   addiu $25,$zero,0x20
   beq $24,$25,ascii_space
   nop
   addiu $25,$zero,0x81
   bne $24,$25,trimmed
   nop
   lbu $24,1($a1)
   addiu $25,$zero,0x40
   bne $24,$25,trimmed
   nop
   b trim
   addiu $a1,$a1,2
  ascii_space:
   b trim
   addiu $a1,$a1,1
  trimmed:
   sd $a1,8($sp)
   lw $24,0($a0)
   sw $24,32($sp)
   lw $24,4($a0)
   sw $24,36($sp)
   jal {MEASURE}
   nop
   # Rare four-digit quantities fit in the same numerical field.
   slti $24,$v0,41
   bnez $24,position
   nop
   mtc1 $v0,$f0
   cvt.s.w $f0,$f0
   lui $24,0x421c
   mtc1 $24,$f1
   div.s $f1,$f1,$f0
   ld $a0,0($sp)
   lwc1 $f2,32($sp)
   mul.s $f2,$f2,$f1
   swc1 $f2,0($a0)
   lwc1 $f2,36($sp)
   mul.s $f2,$f2,$f1
   swc1 $f2,4($a0)
   jal {MEASURE}
   ld $a1,8($sp)
  position:
   ld $a0,0($sp)
   ld $a1,8($sp)
   lw $a2,16($sp)
   lw $a3,20($sp)
   lw $8,24($sp)
   lw $24,28($sp)
   beqz $24,right_align
   nop
   srl $v0,$v0,1
   b draw
   addiu $a2,$a2,{center_delta}
  right_align:
   addiu $a2,$a2,{right_delta}
  draw:
   jal {DRAW}
   subu $a2,$a2,$v0
   ld $a0,0($sp)
   lw $24,32($sp)
   sw $24,0($a0)
   lw $24,36($sp)
   sw $24,4($a0)
   ld $ra,56($sp)
   jr $ra
   addiu $sp,$sp,64
  bypass:
   j {DRAW}
   nop
  ''')
 primary=number_stub('$s2',128,174,26,15)
 secondary=number_stub('$s0',140,184,24,15)
 data,allocated=extend(source,meta,payload);assert allocated==start
 def word(addr,expected,new):
  pos=file_offset(source,addr);old,=struct.unpack_from('<I',source,pos);assert old==expected,(hex(addr),hex(old),hex(expected));struct.pack_into('<I',data,pos,new);changes.append({'address':hex(addr),'old':hex(old),'new':hex(new)})
 def jal(addr,target,orig=DRAW):
  word(addr,0x0c000000|orig>>2,0x0c000000|target>>2);hooks[hex(addr)]=hex(target)
 def pointer(hi,lo,old,new):
  h,=struct.unpack_from('<I',source,file_offset(source,hi));l,=struct.unpack_from('<I',source,file_offset(source,lo));assert h>>26==15 and l>>26==9
  assert ((h&65535)<<16)+((l&65535) if l&32768==0 else (l&65535)-65536)==old,(hex(hi),hex(lo),hex(old))
  word(hi,h,(h&0xffff0000)|((new+0x8000)>>16));word(lo,l,(l&0xffff0000)|(new&65535))
 for high,low,old,text in [(hi,lo,old,text) for old,hi,lo,text in HELP]:pointer(high,low,old,labels[text])
 for site in [0x115938,0x115c3c]:jal(site,mobility)
 for site in [0x115988,0x115c8c]:jal(site,armor)
 for site in [0x117c8c,0x117dbc]:jal(site,none)
 jal(0x18ee68,center,0x17fff0)
 jal(0x172ba4,primary,0x7e1ed4)
 jal(0x17447c,secondary)
 # Forecast applies the active-Spirit text after the yellow header on both sides.
 word(0x179e9c,0x24c6015a,0x24c60164)
 word(0x17a90c,0x24c6002d,0x24c60037)
 pointer(0x179e48,0x179e50,0x4c2378,labels['So'])
 pointer(0x17a8b8,0x17a8c0,0x4c2378,labels['So'])
 # The source line is shared by the two-line End Phase confirmation.
 pos=file_offset(source,0x4a3728);before=source[pos:source.index(0,pos)+1];assert before[:-1].decode('cp932')=='フェイズを終了します。'
 after=encode('End phase.');assert len(after)<=len(before);data[pos:pos+len(before)]=after.ljust(len(before),b'\0')
 changes.append({'address':'0x4a3728','english':'End phase.'})
 meta['target_sha256']=sha(data)
 return bytes(data),{'changes':changes,'hooks':hooks,'labels':labels,'help':[{ 'address':hex(a),'english':s} for a,_,_,s in HELP]}
