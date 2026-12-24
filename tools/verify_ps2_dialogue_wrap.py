"""Exercise the patched native message entry points with the real extractor and VWF measurement."""
import struct
import unicodedata
from unicorn import UC_HOOK_CODE, mips_const as reg
from verify_ps2_font import machine
from verify_ps2_screen_layout import call
from textfit import encode
from fix_ps2_dialogue_wrap import FACE_DRAW,SYSTEM_DRAW,MEASURE,DRAW

OBJ=0x900000
TEXT=0x910000


def verify(elf, metadata, campaign_pages=()):
    vm=machine(elf,reg.UC_CPU_MIPS64_5KF)
    captured=[]
    vertical=int(metadata['vertical_override_va'],16)
    def stub(u,pc,size,_):
        if pc==DRAW:
            ctx=u.reg_read(reg.UC_MIPS_REG_A0);ptr=u.reg_read(reg.UC_MIPS_REG_A1)
            raw=bytes(u.mem_read(ptr,512)).split(b'\0')[0]
            captured.append({'raw':raw,'ctx':ctx,'font':bytes(u.mem_read(ctx,0x54)),
                             'x':u.reg_read(reg.UC_MIPS_REG_A2),'y':u.reg_read(reg.UC_MIPS_REG_A3),
                             'bound':u.reg_read(reg.UC_MIPS_REG_T0),
                             'vertical':struct.unpack('<f',u.mem_read(vertical,4))[0]})
        elif pc in (0x36b3d8,0x36ae10):
            a0=u.reg_read(reg.UC_MIPS_REG_A0);a1=u.reg_read(reg.UC_MIPS_REG_A1)
            rhs=bytes(u.mem_read(a1,256)).split(b'\0')[0]
            if pc==0x36b3d8:
                lhs=bytes(u.mem_read(a0,512)).split(b'\0')[0]
                index=lhs.find(rhs);u.reg_write(reg.UC_MIPS_REG_V0,a0+index if index>=0 else 0)
            else:
                u.mem_write(a0,rhs+b'\0');u.reg_write(reg.UC_MIPS_REG_V0,a0)
        elif pc!=0x131958:
            return
        u.reg_write(reg.UC_MIPS_REG_PC,u.reg_read(reg.UC_MIPS_REG_RA))
    vm.hook_add(UC_HOOK_CODE,stub)
    results=[]
    def run(text,mode=0,y=300,expected=None):
        captured.clear()
        vm.mem_write(OBJ,bytes(0x400))
        base=OBJ+(0x190 if mode else 0x198)
        font=struct.pack('<2f',20 if mode else 22,24 if mode else 28)+bytes(0x54-8)
        for i in range(3):vm.mem_write(base+i*0x54,font)
        vm.mem_write(OBJ+0x9c,struct.pack('<2I',16,y))
        vm.mem_write(OBJ+(0x28c if mode else 0x2dc),struct.pack('<I',TEXT))
        vm.mem_write(OBJ+0x2f0,struct.pack('<I',1))
        vm.mem_write(TEXT,encode(text)+b'\0')
        vm.reg_write(reg.UC_MIPS_REG_A0,OBJ)
        vm.reg_write(reg.UC_MIPS_REG_RA,0x920000)
        vm.emu_start(SYSTEM_DRAW if mode else FACE_DRAW,0x920000,count=2000000)
        assert vm.reg_read(reg.UC_MIPS_REG_PC)==0x920000,'dialogue renderer did not return'
        # No state leaks to the next page or other windows.
        for i in range(3):assert bytes(vm.mem_read(base+i*0x54,0x54))==font
        wanted=' '.join((text if expected is None else expected).replace('@',' ').split())
        actual=' '.join(' '.join(unicodedata.normalize('NFKC',v['raw'].decode('cp932')) for v in captured).split())
        assert actual==wanted,(wanted,actual)
        assert len(captured)<=3
        sizes=[struct.unpack_from('<2f',v['font']) for v in captured]
        assert len(set(sizes))==1,sizes
        assert all(v['bound']==(560 if mode else 440) for v in captured)
        assert all(v['vertical']==((20 if mode else 22) if sizes[0][0]<(20 if mode else 22) else 0) for v in captured)
        assert vm.mem_read(vertical,4)==bytes(4)
        assert sizes[0][1]==(24 if mode else 28)
        widths=[]
        for v in captured:
            vm.mem_write(v['ctx'],v['font']);vm.mem_write(TEXT,v['raw']+b'\0')
            call(vm,MEASURE,v['ctx'],TEXT)
            widths.append(vm.reg_read(reg.UC_MIPS_REG_V0))
            vm.mem_write(v['ctx'],font)
        assert max(widths)<=(560 if mode else 440),widths
        assert [v['y'] for v in captured]==[y+(8 if mode else 55)+(28 if mode else 30)*i for i in range(len(captured))]
        assert all(v['x']==16+(24 if mode else 8 if y>=122 else 192) for v in captured)
        results.append({'mode':'system' if mode else 'face','font_width':sizes[0][0],'height':sizes[0][1],
                        'line_count':len(captured),'widths':widths,'lines':[unicodedata.normalize('NFKC',v['raw'].decode('cp932')) for v in captured]})
        return sizes[0][0],len(captured)
    assert run('Hugo「Ready!」')==(22,1)
    assert run('Hugo「Ready!@　Move out!」')==(22,2)
    # Same content deliberately authored as one overlong line and a short line.
    text='Hugo「We should move out immediately and defend the city before the enemy forces arrive.@　Everyone, stay alert!」'
    width,n=run(text);assert width==22 and n==3,(width,n)
    # Four or more default-width rows are necessary, so the renderer must use
    # the same reduced horizontal dimension across all three rows.
    long='Hugo「'+('We need to keep everyone safe until the enemy forces have withdrawn. '*4).strip()+'」'
    # The original extractor handles three lines, so distribute the input to
    # stay within the original row byte capacity.
    words=long.split(' ');third=len(words)//3;long='@　'.join(' '.join(words[i:j]) for i,j in [(0,third),(third,2*third),(2*third,len(words))])
    width,n=run(long);assert width<22 and n==3,(width,n)
    assert run('Hugo「Ready!」')==(22,1)
    run(text,y=40)
    run(text,mode=1)
    # The genuine extractor resolves nickname placeholders through the native
    # name fields. The fixture supplies only the standard libc operations.
    vm.mem_write(0x3c8cb4,struct.pack('<I',0x930000))
    vm.mem_write(0x930000,(encode('Maxwell')+b'\0').ljust(16,b'\0'))
    vm.mem_write(0x930010,(encode('Eleanor')+b'\0').ljust(16,b'\0'))
    renamed='#男愛称「#女愛称, we should move out immediately and defend the city before the enemy forces arrive.@　Everyone, stay alert!」'
    run(renamed,expected=renamed.replace('#男愛称','Maxwell').replace('#女愛称','Eleanor'))
    for page in campaign_pages:
        run(page)
    # Execute the actual Latin vertex hook with and without a scoped override.
    # Horizontal width remains 11 while the vertical glyph height is 22.
    def fbits(v):return struct.unpack('<I',struct.pack('<f',v))[0]
    def freg(n):return getattr(reg,'UC_MIPS_REG_F'+str(n))
    for override,expected in [(22.0,22.0),(0.0,11.0)]:
        vm.mem_write(vertical,struct.pack('<f',override))
        vm.mem_write(0x715604,struct.pack('<f',11.0))
        vm.reg_write(reg.UC_MIPS_REG_T9,0x715600)
        vm.reg_write(freg(13),fbits(40.0));vm.reg_write(freg(17),fbits(40.0))
        vm.reg_write(freg(14),fbits(10.0));vm.reg_write(freg(18),fbits(21.0))
        vm.emu_start(0x7cfe10,0x7cfe1c,count=100)
        for n,v in [(15,40+expected),(19,40+expected),(14,10),(18,21)]:
            assert vm.reg_read(freg(n))&0xffffffff==fbits(v),(n,v)
    vm.mem_write(vertical,bytes(4))
    return results
