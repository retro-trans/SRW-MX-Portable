"""Correct 4x font stroke weight on the current PS2 build."""
import json
import shutil
import struct
from pathlib import Path

import pycdlib
from PIL import Image, ImageDraw, ImageFont
from ps2_font4x import rasterize, GLYPH_BYTES, ROOT, latin
from fix_ps2_library import file_offset
from verify_ps2_font import verify as verify_font
from verify_ps2_dialogue_wrap import verify as verify_dialogue
from build_ps2_font import digest_file
import title_footer

VERSION='0.9.11'
SOURCE=ROOT/'work/output/SRWMX_PS2_EN_0.9.10.iso'
OUTPUT=ROOT/f'work/output/SRWMX_PS2_EN_{VERSION}.iso'
EXE='/SLPS_253.45;1'


def bitmap(atlas,index):
    packed=atlas[(index-1)*GLYPH_BYTES:index*GLYPH_BYTES]
    values=[value for b in packed for value in (b&15,b>>4)]
    im=Image.new('L',(96,96));im.putdata([v*17 for v in values])
    return im


def stem(atlas,entry):
    im=bitmap(atlas,entry['index'])
    # Straight lower/capital stem area below the dot or top serif.
    runs=[]
    for y in range(46,64):
        row=[x for x in range(96) if im.getpixel((x,y))>=12*17]
        if row:
            longest=length=1
            for a,b in zip(row,row[1:]):
                length=length+1 if b==a+1 else 1
                longest=max(longest,length)
            runs.append(longest)
    return sorted(runs)[len(runs)//2]


def compare(old,new,old_meta,new_meta):
    by_char={g['character']:g for g in new_meta}
    old_by_char={g['character']:g for g in old_meta}
    data=[]
    for ch in 'Iilhnrt':
        g=by_char[ch];before=stem(old,old_by_char[ch]);after=stem(new,g)
        data.append({'glyph':ch,'native_4x_stem_before':before,'native_4x_stem_after':after,
                     'advance':g['width'],'sampled_width_22':g['width']*22//24})
    assert next(x for x in data if x['glyph']=='l')['native_4x_stem_before'] > next(x for x in data if x['glyph']=='l')['native_4x_stem_after']
    assert next(x for x in data if x['glyph']=='i')['native_4x_stem_before'] > next(x for x in data if x['glyph']=='i')['native_4x_stem_after']
    # Render a technical specimen from the actual packed glyphs at the face
    # dialogue's integer native advance and 4x resolution. This is an atlas
    # preview rather than a screenshot from PCSX2.
    samples=['I i l h n r t    III iii lll', 'I will fill little hills.']
    font=ImageFont.truetype(latin.FONT,24)
    margin=24;size=22
    width=max(sum((by_char[c]['width']*size//24)*4 for c in line) for line in samples)+margin*2
    image=Image.new('RGB',(width,440),(17,25,33));draw=ImageDraw.Draw(image)
    for y,label,atlas in [(16,'Before — stretched 4x atlas',old),(234,'After — native 4x outline',new)]:
        draw.text((margin,y),label,font=font,fill=(167,192,211))
        for i,line in enumerate(samples):
            x=margin
            for ch in line:
                g=by_char[ch];advance=g['width']*size//24*4
                im=bitmap(atlas,g['index']).crop((0,0,g['width']*4,96)).resize((advance,size*4),Image.Resampling.BILINEAR)
                image.paste((250,250,250),(x,y+36+i*78,x+advance,y+36+i*78+size*4),im)
                x+=advance
    folder=ROOT/'work/ui/ps2';folder.mkdir(parents=True,exist_ok=True)
    preview=folder/f'font_weight_{VERSION}_comparison.png';image.save(preview)
    return data,preview


def patch(elf):
    meta=json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text(encoding='utf8'))
    old_table,old_atlas,_,old_glyphs=rasterize()
    table,atlas,_,glyphs=rasterize(horizontal_fix=True)
    assert table==old_table and len(atlas)==len(old_atlas)
    table_offset=file_offset(elf,int(meta['table_va'],16))
    atlas_offset=file_offset(elf,int(meta['atlas_va'],16))
    assert elf[table_offset:table_offset+len(table)]==table
    assert elf[atlas_offset:atlas_offset+len(atlas)]==old_atlas
    patched=bytearray(elf);patched[atlas_offset:atlas_offset+len(atlas)]=atlas
    # Verify all original high-resolution outline widths and baselines survive.
    for g in glyphs:
        if g['character']==' ':continue
        ink=g['ink_bounds'];source=g['source_bounds']
        assert ink[2]-ink[0]==source[2]-source[0] and ink[1]==source[1] and ink[3]==source[3]
    _,offset,va,_,size,*_=struct.unpack_from('<8I',elf,148)
    meta.update(glyphs=glyphs,segment_offset=hex(offset),segment_va=hex(va),segment_bytes=size,
                horizontal_glyph_rescaling=False)
    metrics,preview=compare(old_atlas,atlas,old_glyphs,glyphs)
    return bytes(patched),meta,{'atlas_offset':atlas_offset,'atlas_bytes':len(atlas),'glyph_count':len(glyphs),
                                'advances_unchanged':True,'outline_rescaling':False,'stems':metrics,
                                'comparison':preview.relative_to(ROOT).as_posix()}


def build():
    assert not OUTPUT.exists()
    previous=json.loads((ROOT/'work/output/ps2_dialogue_wrap_0.9.10_verification.json').read_text(encoding='utf8'))
    disc=pycdlib.PyCdlib();disc.open(str(SOURCE))
    with disc.open_file_from_iso(iso_path=EXE) as f:old=f.read()
    elf,meta,report=patch(old)
    elf,_=title_footer.patch(elf,'PS2',VERSION)
    assert len(elf)==len(old)
    # Font tests use the original Japanese font for fallback comparisons.
    original=(ROOT/'work/source/ps2/SLPS_253.45').read_bytes()
    native=verify_font(original,elf,meta)
    report['native_font_checks']={k:v for k,v in native.items() if not isinstance(v,list)}
    report['dialogue_checks']=verify_dialogue(elf,previous)
    print('Native glyph, spacing and dialogue checks passed. Writing ISO.',flush=True)
    pos=disc.get_record(iso_path=EXE).extent_location()*2048
    staging=OUTPUT.with_suffix('.partial');assert not staging.exists()
    shutil.copyfile(SOURCE,staging)
    with staging.open('r+b') as f:f.seek(pos);f.write(elf)
    check=pycdlib.PyCdlib();check.open(str(staging))
    for path,name in [('iso_path',EXE),('udf_path','/SLPS_253.45')]:
        with check.open_file_from_iso(**{path:name}) as f:assert f.read()==elf
    check.close();disc.close()
    report.update(version=VERSION,source_version='0.9.10',target_sha256=digest_file(staging),
                  bytes=staging.stat().st_size,footer=title_footer.verify_iso(staging,'PS2',VERSION),
                  all_other_disc_resources_unchanged=True,playtest='pending')
    staging.rename(OUTPUT)
    (ROOT/f'work/output/ps2_font_weight_{VERSION}_verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(OUTPUT,report['target_sha256'],flush=True)


if __name__=='__main__':build()
