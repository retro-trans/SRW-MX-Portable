"""Check both Objectives footer branches through the native text renderer."""
from insert_text import encode
from verify_ps2_objective_footer import draw, geometry
from fix_ps2_objective_stage_label import STAGE_NUMBER_X


def verify(elf, report):
    cases = []
    for chapter, title in (
        (0, 'Prologue'), (1, 'Visitors from the Beyond'), (2, 'The Immortal Machine, Getter Robo'),
        (9, 'Stage Title'), (10, 'Stage Title'), (28, 'Tragedy Beneath the Moon'),
        (54, 'Stage Title'), (55, 'Stage Title'), (58, 'Stage Title'),
    ):
        for x, y in ((12, 38), (0, 0), (28, 64)):
            rows = [d for d in draw(elf, chapter, x, y, title) if d['raw']]
            late = chapter >= 55
            label = 'Final Stage' if late else 'Stage'
            assert rows[0]['raw'] == encode(title)[:-1].hex()
            assert rows[1]['raw'] == encode(label)[:-1].hex()
            assert len(rows) == (2 if late else 3)
            assert rows[0]['x'] == x+128 and rows[1]['x'] == x+24
            assert all(d['y'] == y+264 and d['font'] == [20, 24] for d in rows)
            if not late:
                assert rows[2]['raw'] == str(chapter).encode('ascii').hex()
                assert rows[2]['renderer'] == '0x130d78'
                assert rows[2]['x'] == x+STAGE_NUMBER_X
            # Measure actual glyph geometry for each branch and digit width.
            glyphs = [geometry(elf,d) for d in rows]
            ordered = glyphs[1:]+glyphs[:1]
            assert len({g['baseline'] for line in ordered for g in line}) == 1
            gaps = [min(g['left'] for g in b)-max(g['right'] for g in a)
                    for a,b in zip(ordered,ordered[1:])]
            assert min(gaps) >= 8, (chapter, gaps)
            cases.append({'stage': chapter, 'label': label, 'origin': [x,y],
                          'minimum_gap': min(gaps)})
    return {'draw_cases': cases, 'stage_titles_and_numbers_preserved': True,
            'same_font_baseline': True}
