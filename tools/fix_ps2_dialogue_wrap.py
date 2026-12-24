"""Wrap native PS2 message pages before drawing. Use one width for the page."""
import json
import struct
from pathlib import Path

import keystone
from ps2_translation_native import extend, sha
from ps2_font4x import FILE_BIAS
from fix_ps2_library import file_offset

ROOT = Path(__file__).resolve().parents[1]
FACE_DRAW = 0x17dc38
SYSTEM_DRAW = 0x17e6e0
EXTRACT = 0x17d498
MEASURE = 0x1319c0
DRAW = 0x130610


def patch(source):
    meta = json.loads((ROOT/'work/build/ps2/screen_layout_0.9.7/patch.json').read_text())
    _, offset, va, _, size, *_ = struct.unpack_from('<8I',source,148)
    assert offset+size == len(source)
    meta.update(segment_offset=hex(offset),segment_va=hex(va),segment_bytes=size,target_sha256=sha(source))
    start = (va+size+15)&~15
    entry = start+16
    vertical_hi,vertical_lo = start>>16,start&65535
    # Expanded native rows are temporary, so the original script, substitutions,
    # user-defined names and saves retain their exact text and control codes.
    # 3 x 512 original rows, 3 x 512 layout rows, 1536-byte flattened text.
    # Local variables and saved registers occupy the end of the 0x1300 frame.
    asm = f'''
      .set noreorder
      .option pic0
    face:
      b common
      move $a1,$zero
    system:
      b common
      addiu $a1,$zero,1
    common:
      addiu $sp,$sp,-0x1300
      sd $ra,0x12e8($sp)
      sd $fp,0x12e0($sp)
      sd $s7,0x12d8($sp)
      sd $s6,0x12d0($sp)
      sd $s5,0x12c8($sp)
      sd $s4,0x12c0($sp)
      sd $s3,0x12b8($sp)
      sd $s2,0x12b0($sp)
      sd $s1,0x12a8($sp)
      sd $s0,0x12a0($sp)
      move $s0,$a0
      move $s1,$a1
      beqz $s1,face_setup
      nop
      lw $v0,0x28c($s0)
      addiu $s2,$s0,0x190
      b setup
      addiu $s3,$zero,560
    face_setup:
      lw $v0,0x2dc($s0)
      addiu $s2,$s0,0x198
      addiu $s3,$zero,440
    setup:
      beqz $v0,return
      sw $v0,0x1214($sp)
      lw $8,0($s2)
      lw $9,0x54($s2)
      lw $10,0xa8($s2)
      sw $8,0x1200($sp)
      sw $9,0x1204($sp)
      sw $10,0x1208($sp)
      mtc1 $8,$f0
      cvt.w.s $f0,$f0
      mfc1 $s6,$f0
      sw $s6,0x120c($sp)
      sw $sp,0x1210($sp)
      move $s5,$zero
      move $s4,$sp
      move $s7,$zero
    extract_rows:
      lw $a0,0x1214($sp)
      move $a1,$s4
      jal {EXTRACT}
      move $a2,$s5
      move $a0,$s2
      jal {MEASURE}
      move $a1,$s4
      slt $v1,$s7,$v0
      movn $s7,$v0,$v1
      addiu $s5,$s5,1
      sltiu $v0,$s5,3
      bnez $v0,extract_rows
      addiu $s4,$s4,512
      slt $v0,$s3,$s7
      beqz $v0,draw_rows
      nop
      # System boxes also show menus, numbered objectives and notifications.
      # Only reflow their quoted/thought dialogue, preserving other authored rows.
      beqz $s1,flatten
      move $8,$sp
      move $9,$zero
    find_quote:
      lbu $10,0($8)
      beqz $10,next_quote_row
      nop
      lbu $11,1($8)
      addiu $12,$zero,0x81
      bne $10,$12,quote_next
      nop
      addiu $12,$zero,0x75
      beq $11,$12,flatten
      nop
      addiu $12,$zero,0x69
      beq $11,$12,flatten
      nop
    quote_next:
      b find_quote
      addiu $8,$8,2
    next_quote_row:
      addiu $9,$9,1
      sltiu $v0,$9,3
      beqz $v0,draw_rows
      sll $8,$9,9
      b find_quote
      addu $8,$8,$sp
    flatten:
      # Reflow only pages whose existing lines would invoke native compression.
      # The extractor has already expanded all editable names into SJIS glyphs.
      addiu $8,$sp,0xc00
      move $9,$sp
      move $10,$zero
      move $11,$zero
      move $12,$8
    flatten_char:
      lbu $13,0($9)
      beqz $13,flatten_row_end
      nop
      lbu $14,1($9)
      addiu $15,$zero,0x81
      bne $13,$15,flatten_nonspace
      nop
      addiu $15,$zero,0x40
      bne $14,$15,flatten_nonspace
      nop
      addiu $11,$zero,1
      b flatten_char
      addiu $9,$9,2
    flatten_nonspace:
      beqz $11,flatten_copy
      nop
      beq $8,$12,flatten_copy
      nop
      addiu $15,$zero,0x81
      sb $15,0($8)
      addiu $15,$zero,0x40
      sb $15,1($8)
      addiu $8,$8,2
    flatten_copy:
      sb $13,0($8)
      sb $14,1($8)
      addiu $8,$8,2
      addiu $9,$9,2
      move $11,$zero
      b flatten_char
      nop
    flatten_row_end:
      addiu $10,$10,1
      sltiu $v0,$10,3
      beqz $v0,flatten_done
      addiu $11,$zero,1
      sll $9,$10,9
      b flatten_char
      addu $9,$9,$sp
    flatten_done:
      sb $zero,0($8)
      # Try all three rows at the default width. Only when that fails do we
      # reduce the shared horizontal dimension and retry, retaining height.
    attempt:
      mtc1 $s6,$f0
      cvt.s.w $f0,$f0
      swc1 $f0,0($s2)
      addiu $s4,$sp,0x600
      sw $s4,0x1210($sp)
      sb $zero,0($s4)
      sb $zero,512($s4)
      sb $zero,1024($s4)
      addiu $fp,$sp,0xc00
      move $s5,$zero
      move $s7,$s4
    next_word:
      lbu $8,0($fp)
      beqz $8,layout_done
      move $9,$fp
      sw $s7,0x1220($sp)
    word_end:
      lbu $8,0($9)
      beqz $8,word_found
      nop
      lbu $10,1($9)
      addiu $11,$zero,0x81
      bne $8,$11,word_scan
      nop
      addiu $11,$zero,0x40
      beq $10,$11,word_found
      nop
    word_scan:
      b word_end
      addiu $9,$9,2
    word_found:
      sw $9,0x1224($sp)
      move $10,$9
      lbu $8,0($9)
      bnez $8,word_follow
      nop
      b word_length
      sw $10,0x1228($sp)
    word_follow:
      addiu $10,$10,2
      sw $10,0x1228($sp)
    word_length:
      subu $8,$9,$fp
      subu $10,$s7,$s4
      or $11,$10,$s5
      beqz $11,no_separator
      nop
      addiu $8,$8,2
    no_separator:
      addu $8,$8,$10
      sltiu $8,$8,512
      beqz $8,too_wide
      nop
      beqz $11,copy_word
      nop
      addiu $8,$zero,0x81
      sb $8,0($s7)
      addiu $8,$zero,0x40
      sb $8,1($s7)
      addiu $s7,$s7,2
    copy_word:
      move $8,$fp
    copy_letters:
      beq $8,$9,measure_candidate
      nop
      lbu $10,0($8)
      lbu $11,1($8)
      sb $10,0($s7)
      sb $11,1($s7)
      addiu $8,$8,2
      b copy_letters
      addiu $s7,$s7,2
    measure_candidate:
      sb $zero,0($s7)
      move $a0,$s2
      jal {MEASURE}
      move $a1,$s4
      slt $v0,$s3,$v0
      bnez $v0,too_wide
      nop
      b next_word
      lw $fp,0x1228($sp)
    too_wide:
      lw $s7,0x1220($sp)
      sb $zero,0($s7)
      beq $s7,$s4,reduce_width
      nop
      addiu $s5,$s5,1
      sltiu $v0,$s5,3
      beqz $v0,reduce_width
      addiu $s4,$s4,512
      move $s7,$s4
      b next_word
      sb $zero,0($s4)
    reduce_width:
      addiu $s6,$s6,-1
      # The general VWF treats exactly half-width as its numeric widget style.
      # Avoid that one size when computing horizontal dialogue compression.
      mtc1 $s6,$f0
      cvt.s.w $f0,$f0
      add.s $f0,$f0,$f0
      lwc1 $f1,4($s2)
      c.eq.s $f0,$f1
      bc1f width_valid
      nop
      addiu $s6,$s6,-1
    width_valid:
      slti $v0,$s6,4
      beqz $v0,attempt
      nop
      # Every original row is bounded by the existing message extractor.
      # Fall back to those rows at a common small width for pathological input.
      addiu $s6,$zero,4
      sw $sp,0x1210($sp)
    layout_done:
      mtc1 $s6,$f0
      cvt.s.w $f0,$f0
      swc1 $f0,0($s2)
      swc1 $f0,0x54($s2)
      swc1 $f0,0xa8($s2)
    draw_rows:
      lw $s4,0x1210($sp)
      move $s5,$zero
      move $s7,$s2
      move $fp,$zero
    draw_loop:
      lbu $v0,0($s4)
      beqz $v0,draw_next
      nop
      move $a0,$s7
      addiu $a1,$zero,7
      bnez $s1,draw_color
      nop
      lw $v0,0x2f0($s0)
      bnez $v0,draw_color
      nop
      addiu $a1,$zero,17
    draw_color:
      jal 0x131958
      addiu $a2,$zero,0x80
      lw $a2,0x9c($s0)
      lw $a3,0xa0($s0)
      beqz $s1,face_position
      nop
      addiu $a2,$a2,24
      addiu $a3,$a3,8
      b draw_position
      nop
    face_position:
      slti $v0,$a3,122
      beqz $v0,face_left
      addiu $a3,$a3,55
      b draw_position
      addiu $a2,$a2,192
    face_left:
      addiu $a2,$a2,8
    draw_position:
      # Keep the Latin glyph height at its unscaled size while the page
      # uses a smaller horizontal advance. The global font draw hook only
      # consults this value during the scoped message draw call.
      lui $8,{vertical_hi}
      ori $8,$8,{vertical_lo}
      lw $9,0x120c($sp)
      lw $10,0x1200($sp)
      slt $9,$s6,$9
      movz $10,$zero,$9
      sw $10,0($8)
      addu $a3,$a3,$fp
      move $a0,$s7
      move $a1,$s4
      jal {DRAW}
      move $8,$s3
      lui $8,{vertical_hi}
      ori $8,$8,{vertical_lo}
      sw $zero,0($8)
    draw_next:
      addiu $fp,$fp,30
      beqz $s1,draw_advance
      nop
      addiu $fp,$fp,-2
    draw_advance:
      addiu $s5,$s5,1
      addiu $s4,$s4,512
      sltiu $v0,$s5,3
      bnez $v0,draw_loop
      addiu $s7,$s7,0x54
      lw $8,0x1200($sp)
      lw $9,0x1204($sp)
      lw $10,0x1208($sp)
      sw $8,0($s2)
      sw $9,0x54($s2)
      sw $10,0xa8($s2)
    return:
      ld $s0,0x12a0($sp)
      ld $s1,0x12a8($sp)
      ld $s2,0x12b0($sp)
      ld $s3,0x12b8($sp)
      ld $s4,0x12c0($sp)
      ld $s5,0x12c8($sp)
      ld $s6,0x12d0($sp)
      ld $s7,0x12d8($sp)
      ld $fp,0x12e0($sp)
      ld $ra,0x12e8($sp)
      jr $ra
      addiu $sp,$sp,0x1300
    '''
    ks=keystone.Ks(keystone.KS_ARCH_MIPS,keystone.KS_MODE_MIPS64|keystone.KS_MODE_LITTLE_ENDIAN)
    main=bytes(ks.asm(asm,entry)[0])
    glyph_entry=entry+len(main)
    # Existing 4x Latin draw hook sets both vertical vertices from the chosen
    # font width. Substitute the original dialogue glyph height only when the
    # scoped message draw requested horizontal compression.
    vertices=f"""
      .set noreorder
      .option pic0
      lui $8,{vertical_hi}
      ori $8,$8,{vertical_lo}
      lw $8,0($8)
      beqz $8,normal_height
      lwc1 $f10,4($25)
      mtc1 $8,$f10
    normal_height:
      add.s $f15,$f13,$f10
      j 0x7cfe18
      nop
    """
    # Avoid clobbering the native fifth argument in the generic glyph draw.
    # $24 is the original font hook's already-clobbered scratch register.
    vertices=vertices.replace('$8','$24')
    glyph=bytes(ks.asm(vertices,glyph_entry)[0])
    code=bytes(16)+main+glyph
    data,actual=extend(source,meta,code);assert actual==start
    pos=file_offset(source,0x7cfe10)
    assert source[pos:pos+8]==bytes.fromhex('04002ac7c06b0a46')
    struct.pack_into('<2I',data,pos,0x08000000|glyph_entry>>2,0)
    hooks=[]
    for site,target,expected in [(FACE_DRAW,entry,0x27bdfeb0),(SYSTEM_DRAW,entry+8,0x27bdfed0)]:
        pos=site-FILE_BIAS
        assert struct.unpack_from('<I',source,pos)[0]==expected,hex(site)
        old=source[pos:pos+8]
        struct.pack_into('<2I',data,pos,0x08000000|target>>2,0)
        hooks.append({'site':hex(site),'entry':hex(target),'before':old.hex()})
    meta['target_sha256']=sha(data)
    return bytes(data),{'hooks':hooks,'code_va':hex(start),'code_bytes':len(code),'face_width':440,'system_width':560,'max_lines':3,'runtime_word_wrap':True,'uniform_width':True,'vertical_override_va':hex(start),'glyph_entry':hex(glyph_entry),'horizontal_only':True}
