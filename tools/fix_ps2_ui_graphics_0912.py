"""Redraw native forecast badges and Will labels within their real texture crops."""
from pathlib import Path
from PIL import Image,ImageDraw
from ps2_graphics_port import p2ig_textures,fake_tx48,redraw_forecast_badge,PS2_FORECAST_BADGES
from fix_ps2_forecast_badges import picture
from patch_battle_hud import render,picture as hud_picture
from patch_at_field import SPECS,palette,sha
import redraw_wnd as wnd

ROOT=Path(__file__).resolve().parents[1]

# 36px action tiles and the companion 24px tiles use the same frame design.
BADGES=PS2_FORECAST_BADGES


def patch(wnd_source,static_source,preview):
 preview.mkdir(parents=True,exist_ok=True)
 native=(ROOT/'work/source/ps2/WND.BIN').read_bytes();rows={r['name']:r for r in p2ig_textures(native)};old={r['name']:r for r in p2ig_textures(wnd_source)}
 result=bytearray(wnd_source);records=[]
 sheet=Image.new('RGB',(720,8*140),(24,29,36));draw=ImageDraw.Draw(sheet)
 for i,(suffix,texts) in enumerate(BADGES.items()):
  for j,(name,text) in enumerate(zip(('IM_IC'+suffix,'IM_IC'+suffix+'S'),texts)):
   row=rows[name];assert old[name]==row
   fake=fake_tx48(native,row);pal,(kind,w,h,off)=wnd.palette(fake,0);assert kind==1
   original=fake[off:off+w*h];bounds=picture(native,row).getbbox();side=36 if j==0 else 24;assert bounds==(0,0,side,side)
   pixels,layout=redraw_forecast_badge(fake,text);cap=layout['cap_height']
   for y in range(h):
    for x in range(w):
     if not (2<=x<side-2 and 2<=y<side-2):assert pixels[y*w+x]==original[y*w+x],name
   pos=row['offset']+row['pixel_offset'];result[pos:pos+w*h]=pixels
   assert picture(result,row).getbbox()==bounds,name
   records.append({'asset':name,'text':text,'visible':list(bounds),'cap':cap,'offset':pos,'bytes':len(pixels), 'sha256':sha(pixels)})
   x=j*360;y=i*140;draw.text((x,y),f'{name}  {text}',fill='white')
   for k,raw in enumerate((wnd_source,result)):
    # Show the entire native crop, including the portion previously clipped.
    art=picture(raw,row).crop((0,0,side,side)).resize((side*3,side*3),Image.Resampling.NEAREST)
    sheet.paste(art,(x+k*150,y+20),art)
 sheet.save(preview/'forecast_badges_comparison.png')
 static_native=(ROOT/'work/source/ps2/STATIC.BIN').read_bytes();s=SPECS['PS2'];p=s['pixels'];w=s['size'][0];pal=palette(static_native,'PS2');assert palette(static_source,'PS2')==pal
 static=bytearray(static_source);will=[]
 compare=Image.new('RGB',(420,240),(24,29,36));dr=ImageDraw.Draw(compare)
 for i,(x0,x1) in enumerate(((50,74),(194,218))):
  y0,y1=186,201
  original=b''.join(static_native[p+y*w+x0:p+y*w+x1] for y in range(y0,y1))
  pixels,layout=render(original,pal,{'id':'will_left' if i==0 else 'will_right','box':[x0,y0,x1,y1],'text':'Will','cap':10,'style':'badge'})
  for j,y in enumerate(range(y0,y1)):
   pos=p+y*w+x0;static[pos:pos+x1-x0]=pixels[j*(x1-x0):(j+1)*(x1-x0)]
  will.append({'box':[x0,y0,x1,y1],**layout})
  for j,(label,raw) in enumerate((('Before',static_source),('After',static))):
   x=j*210;y=i*120;dr.text((x,y),label,fill='white')
   art=hud_picture(raw,'PS2').crop((x0-4,183,x1+4,204)).resize((160,105),Image.Resampling.NEAREST)
   compare.paste(art,(x,y+15),art)
 compare.save(preview/'will_badges_comparison.png')
 return bytes(result),bytes(static),{'forecast_badges':records,'will_badges':will}
