"""Build the PS2 v0.9.9 local UI and proofreading test ISO from public v0.9.8."""
import json
import re
import shutil
import struct
import unicodedata
from pathlib import Path

import pycdlib
from unicorn import UC_HOOK_CODE, mips_const as reg
from build_ps2_dialogue import directory_position
from build_ps2_font import patch_udf, digest_file, write_udf_record
from build_reviewed_ps2 import rebuild_slots
from fix_ps2_library import file_offset, sentences, rebuild
from fix_ps2_reported_ui import patch, ROOT
from ps2_database_port import strings
from static2_extract import sections, strtable
from verify_ps2_font import machine
from verify_ps2_screen_layout import call
from insert_text import encode, clean
from apply_burning_tekkoryu_terms import native_line
import textfit
import title_footer

VERSION = '0.9.9'
SOURCE = ROOT/'work/output/SRWMX_PS2_EN_0.9.8.iso'
OUTPUT = ROOT/f'work/output/SRWMX_PS2_EN_{VERSION}.iso'
BASE = ROOT/'work/build/ps2/ui_report_0.9.9'
EXE = '/SLPS_253.45;1'
FIX = '/DATA/FIX00.DAT;1'
MAP = '/DATA/MAP.BIN;1'
SECTOR = 2048
DIALOGUE = {
    ('i021b',15): 'Spiral Castle「...and that Commander Ranking@　of yours is sure to go up.」',
    ('i027a',7): "Misato「All three were taken to Spiral Castle...@　the enemy's headquarters.」",
    ('i081b',187): 'Souichi「...aboard the special-duty ship JBB-1 at sea.@　Linear fields projected from six directions@　will form a stochastic resonance field...」',
    ('i084b',10): "Zero「Spiral Castle's three Mech Generals' chips.@　Once their main bodies were destroyed,@　the chips nearly stopped working, but...」",
    ('s1040',215): 'Souichi「For Operation Doolittle, we must@　protect the T.J. Busters at all costs!」',
    ('s06e40',289): 'Souichi「...The giant creature left Nirai Kanai waters@　and headed north, attacking Kyushu.@　The coastal areas suffered devastating damage.」',
}


def names(text):
    return re.sub(r'\b(Soichi|Yakumo)\b', lambda m: {'Soichi':'Souichi','Yakumo':'Yagumo'}[m[0]], text)


def verify_wrappers(elf, report):
    vm = machine(elf, reg.UC_CPU_MIPS64_MIPS64R2_GENERIC)
    ctx, ptr = 0x900000, 0x910000
    font = struct.pack('<2f',24,24)+bytes(0x30)+struct.pack('<I',1)
    vm.mem_write(ctx,font)
    captured = []
    def draw(u, pc, size, _):
        if pc == 0x130610:
            captured.append((u.reg_read(reg.UC_MIPS_REG_A1),u.reg_read(reg.UC_MIPS_REG_A2),bytes(u.mem_read(ctx,8))))
            u.reg_write(reg.UC_MIPS_REG_PC,u.reg_read(reg.UC_MIPS_REG_RA))
    vm.hook_add(UC_HOOK_CODE,draw)
    results = []
    for site, name, x, control, budget in [
        (0x17348c,'W',100,[(reg.UC_MIPS_REG_S6,1)],16),
        (0x17348c,'A',100,[(reg.UC_MIPS_REG_S6,1)],16),
        (0x172ba4,'  5',100,[(reg.UC_MIPS_REG_S2,174)],40),
        (0x170570,' 15',294,[(reg.UC_MIPS_REG_S1,0x930000)],36),
        (0x170914,'Fortitude',100,[(reg.UC_MIPS_REG_S2,2)],68),
        (0x198dc4,'SH',100,[],18),
        (0x16fa98,'Shield Defense Lv10',100,[],155),
    ]:
        vm.mem_write(0x93009c,bytes(4))
        text_ptr = report['skill_rows'] if site==0x16fa98 else ptr
        vm.mem_write(text_ptr,encode(name));vm.mem_write(ctx,font)
        for r,v in control:vm.reg_write(r,v)
        call(vm,report['wrappers'][site][0],ctx,text_ptr,x,64)
        drawn, dx, dimensions = captured[-1]
        assert vm.mem_read(ctx,len(font))==font
        vm.mem_write(ctx,dimensions)
        call(vm,0x131ba0,ctx,drawn)
        width=struct.unpack('<f',struct.pack('<I',vm.reg_read(reg.UC_MIPS_REG_F0)&0xffffffff))[0]
        assert width<=budget+0.01,(hex(site),name,width,budget)
        if report['wrappers'][site][2] is not None:
            assert abs(dx+width/2-(x+report['wrappers'][site][2]))<=1.1,(name,dx,width)
        results.append({'site':hex(site),'text':name,'width':width,'x':dx})
    return results


def fit_renamed_dialogue(raw, font):
    line = clean(unicodedata.normalize('NFKC',raw.decode('cp932')))
    if max(native_line(x,font) for x in line.split('@')) <= 528:
        return raw
    flat = ' '.join(line.replace('@',' ').split())
    opening = flat.index('「')
    prefix, suffix = flat[:opening+1], '」' if flat.endswith('」') else ''
    body = flat[opening+1:len(flat)-len(suffix) if suffix else None]
    lines, current = [], prefix
    for word in body.split():
        candidate = current + ('' if current == prefix else ' ') + word
        if native_line(candidate+suffix,font) > 528:
            lines.append(current)
            current = '　'+word
        else:
            current = candidate
    lines.append(current+suffix)
    assert len(lines)<=3 and max(native_line(x,font) for x in lines)<=528, flat
    return textfit.encode('@'.join(lines))


def update_story(disc, elf):
    font=json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text())
    meta=json.loads((ROOT/'work/output/ps2_font_0.9.0_verification.json').read_text())['stage30']
    base=struct.unpack_from('<I',elf,0x37e438+40)[0]
    sectors=struct.unpack_from('<204I',elf,file_offset(elf,int(meta['script_sector_table_va'],16)))
    pointers=struct.unpack_from('<203I',elf,file_offset(elf,int(meta['script_name_table_va'],16)))
    edits=[]; records=[]; unresolved=[]
    with disc.open_file_from_iso(iso_path=MAP) as stream:
        for i, pointer in enumerate(pointers):
            at=file_offset(elf,pointer);scene=elf[at:elf.index(0,at)].decode('ascii')
            start=(base+sectors[i])*SECTOR;length=(sectors[i+1]-sectors[i])*SECTOR
            stream.seek(start);raw=stream.read(length)
            count,table=struct.unpack_from('<2I',raw,8)
            replacements={}
            for slot in range(count):
                at=struct.unpack_from('<I',raw,table+4*slot)[0];before=raw[at:raw.index(0,at)]
                old=before.decode('cp932');plain=unicodedata.normalize('NFKC',old)
                if (scene,slot) in DIALOGUE:
                    new=textfit.encode(DIALOGUE[scene,slot])
                elif names(plain)!=plain:
                    # Preserve every command and delimiter, including original SJIS controls.
                    new=before
                    for a,b in [('Soichi','Souichi'),('Yakumo','Yagumo')]:
                        new=new.replace(textfit.encode(a),textfit.encode(b)).replace(a.encode(),b.encode())
                else:continue
                if new!=before:replacements[slot]=fit_renamed_dialogue(new,font)
            if not replacements:continue
            updated=rebuild_slots(raw,replacements)
            if len(updated)>length:
                unresolved.append({'scene':scene,'slots':sorted(replacements)})
                continue
            updated=updated.ljust(length,b'\0')
            assert updated[:8]==raw[:8]
            edits.append((start,updated));records.append({'scene':scene,'slots':sorted(replacements)})
    assert not unresolved,unresolved
    return edits,records


def rename_database(fix,elf):
    sec=sections(fix,0);off,_,n=sec['Strg']
    raw=[];updated=[]
    for i,v in enumerate(strtable(fix,off,n)):
        before=v.encode('cp932')+b'\0';after=before
        for a,b in [('Soichi','Souichi'),('Yakumo','Yagumo')]:
            after=after.replace(textfit.encode(a),textfit.encode(b)).replace(a.encode(),b.encode())
        raw.append(after)
        if after!=before:updated.append(i)
    sent_off,sent_size,_=sec['Sent']
    sent=bytearray(fix[sent_off:sent_off+sent_size])
    lines,pointers=sentences(fix,elf)
    sent_updates=[]
    for i,before in enumerate(lines):
        after=before
        for a,b in [('Soichi','Souichi'),('Yakumo','Yagumo')]:
            after=after.replace(textfit.encode(a),textfit.encode(b)).replace(a.encode(),b.encode())
        if after!=before:
            struct.pack_into('<I',sent,12+i*4,len(sent))
            sent.extend(after)
            sent_updates.append(i)
    struct.pack_into('<I',sent,4,len(sent))
    replacements={}
    if updated:replacements['Strg']=strings('Strg',raw)
    if sent_updates:replacements['Sent']=sent
    return (rebuild(fix,replacements) if replacements else fix), {'names':updated,'sentences':sent_updates}


def build():
    assert not OUTPUT.exists()
    source=pycdlib.PyCdlib();source.open(str(SOURCE))
    with source.open_file_from_iso(iso_path=EXE) as f:old=f.read()
    with source.open_file_from_iso(iso_path=FIX) as f:old_fix=f.read()
    elf,fix,meta,report=patch(old,old_fix)
    elf,footer=title_footer.patch(elf,'PS2',VERSION)
    checks=verify_wrappers(elf,report)
    map_edits,story=update_story(source,elf)
    fix,renamed=rename_database(fix,elf)
    # Existing FIX00 sectors have room for the small name expansion.
    assert (len(fix)+2047)//2048 <= (len(old_fix)+2047)//2048
    dir_elf=directory_position(source,SOURCE,EXE);dir_fix=directory_position(source,SOURCE,FIX)
    fix_position=source.get_record(iso_path=FIX).extent_location()*SECTOR
    map_position=source.get_record(iso_path=MAP).extent_location()*SECTOR
    tmp=OUTPUT.with_suffix('.partial')
    assert not tmp.exists()
    print('Native UI draw checks passed. Writing test disc.',flush=True)
    shutil.copyfile(SOURCE,tmp)
    with tmp.open('r+b') as dst:
        dst.seek(fix_position);dst.write(fix)
        for offset,raw in map_edits:dst.seek(map_position+offset);dst.write(raw)
        dst.seek(0,2);sector=dst.tell()//SECTOR
        dst.write(elf);dst.write(bytes(-len(elf)%SECTOR))
        last=dst.tell()//SECTOR;dst.write(bytes(SECTOR));total=last+1
        assert total*SECTOR<=4700372992
        for pos,extent,length in [(dir_elf,sector,len(elf)),(dir_fix,fix_position//SECTOR,len(fix))]:
            dst.seek(pos+2);dst.write(struct.pack('<I',extent)+struct.pack('>I',extent))
            dst.seek(pos+10);dst.write(struct.pack('<I',length)+struct.pack('>I',length))
        descriptor=16
        while True:
            dst.seek(descriptor*SECTOR);header=dst.read(7);assert header[1:6]==b'CD001'
            if header[0]==255:break
            if header[0] in (1,2):
                dst.seek(descriptor*SECTOR+80);dst.write(struct.pack('<I',total)+struct.pack('>I',total))
            descriptor+=1
        patch_udf(source,dst,sector,len(elf),last)
        entry=source.get_record(udf_path='/data/fix00.dat');entry.set_data_length(len(fix));entry.log_block_recorded=(len(fix)+2047)//2048
        write_udf_record(dst,entry)
    source.close()
    check=pycdlib.PyCdlib();check.open(str(tmp))
    for path,paths in [('iso_path',[EXE,FIX,MAP]),('udf_path',['/SLPS_253.45','/data/fix00.dat','/data/map.bin'])]:
        for name,expected in zip(paths,[elf,fix]):
            with check.open_file_from_iso(**{path:name}) as f:assert f.read()==expected
        with check.open_file_from_iso(**{path:paths[2]}) as f:
            for offset,raw in map_edits:f.seek(offset);assert f.read(len(raw))==raw
    check.close()
    report.update(version=VERSION,source_version='0.9.8',native_draw_checks=checks,story=story,database_names=renamed,footer=title_footer.verify_iso(tmp,'PS2',VERSION),target_sha256=digest_file(tmp),bytes=tmp.stat().st_size,playtest='pending')
    tmp.rename(OUTPUT)
    (ROOT/f'work/output/ps2_ui_report_{VERSION}_verification.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    print(OUTPUT,flush=True)


if __name__=='__main__':build()
