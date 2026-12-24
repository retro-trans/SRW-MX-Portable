"""Apply the user's scoped Burning Gundam and Tekkoryu naming decisions.

Preview by default; --apply updates current source inputs and safe exports.
Historical build artifacts, review-sheet snapshots and contributor packets stay
unchanged. Exact context overrides preserve organization/alias distinctions.
"""
import argparse
import copy
import hashlib
import json
import re
from pathlib import Path

import battle_quotes
import campaign_context_overrides
import campaign_dialogue_layout
import campaign_status
import check_translation
import insert_text
import strip_jp
import textfit
from port_ps2_translations import campaign_sources
from ps2_narration_port import native_width
from record_campaign_context_review import fingerprint

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-11-26'
OUT = ROOT/'work/build/terms_burning_tekkoryu_20261126'
RECORD = ROOT/'work/translation/en/ui/burning_tekkoryu_20261126.en.json'
GOD = {name: name.replace('God', 'Burning') for name in
       ('God Gundam', 'God Slash Typhoon', 'God Slash', 'Erupting God Finger',
        'Sekiha Tenkyo God Finger', 'Double God Finger', 'God Finger', 'God Shadow')}
GOD_QUOTES = {'q06140', 'q06557', 'q06600', 'q06617', 'q06624', 'q06627'}
ALIASES = {
    (7, 292): None,  # Introduces the spoken alias repeated in the next question.
    (12, 53): "Oki told you about Tekkoryu... Hau Dragon, didn't he?",
    (21, 371): "To stop Tekkoryu... Hau Dragon's ambitions.",
    (56, 477): "... You have a transmission from Yuratei, the leader of Hau Dragon... No, Tekkoryu...",
}
REASON = ('User decision 2026-11-26: Burning Gundam and its related techniques; '
          'Tekkoryu for the organization only. Retain Hau Dragon for the fortress '
          'and explicit spoken aliases. Other naming proposals remain pending.')


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')


def burning(text):
    for old, new in sorted(GOD.items(), key=lambda kv: len(kv[0]), reverse=True):
        text = re.sub(r'(?<![A-Za-z])'+re.escape(old)+r'(?![A-Za-z])', new, text)
    return text


def fields(obj, keys, transform):
    if isinstance(obj, dict):
        return {k: transform(v) if k in keys and isinstance(v, str)
                else fields(v, keys, transform) for k, v in obj.items()}
    if isinstance(obj, list):
        return [fields(v, keys, transform) for v in obj]
    return obj


def native_line(line, font):
    brackets = '「」（）'
    return native_width(''.join(c for c in line.replace('　', ' ') if c not in brackets), font) + 24*sum(line.count(c) for c in brackets)


def dual_lines(row, font):
    opening, closing = ('（','）') if row['kind']=='thought' else ('「','」')
    prefix = row['speaker_en']+(' ' if row['kind']=='thought' else '')+opening
    words = row['en'].split()
    lines, current = [], prefix
    for index, word in enumerate(words):
        candidate = current+('' if current in (prefix,'　') else ' ')+word
        measured = candidate+(closing if index==len(words)-1 else '')
        if textfit.px(measured)>352 or native_line(measured,font)>528:
            lines.append(current)
            current = '　'+word
        else:
            current = candidate
    lines.append(current+closing)
    return lines


def organization(stage, row):
    text = row['en']
    key = stage, row['id']
    if key in ALIASES:
        return ALIASES[key] or text, 'explicit alias'
    if re.search(r"Hau Dragon(?:'s)? (?:[Ff]ortress|headquarters)", text):
        return text, 'physical fortress/headquarters'
    if 'Hau Dragon' not in text:
        return text, ''
    assert '鉄甲龍' in row['jp'] or 'ハウドラゴン' in row['jp'], key
    result = text.replace('Hau Dragon', 'Tekkoryu')
    if key in ((18,79),(24,88)):
        result = result.replace('the Tekkoryu', 'Tekkoryu')
    return result, 'organization'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    assert not RECORD.exists(), 'Already applied; preserve this dated audit.'
    OUT.mkdir(parents=True, exist_ok=True)
    planned, originals, edits, kept, checks, failures = {}, {}, [], [], [], []
    font = read(ROOT/'work/build/ps2/font_0.4.60/patch.json')
    layouts_path = campaign_dialogue_layout.PATH
    old_layouts = read(layouts_path)
    layouts = copy.deepcopy(old_layouts)
    layout_by_key = {r['english_key']:r for r in layouts['rows']}
    new_layout_keys = set()

    def stage(path, before, after, safe=False):
        if before == after:
            return
        planned[path] = after
        originals[path.relative_to(ROOT).as_posix()] = before
        if safe:
            destination = path.with_name(path.stem+'.en.json')
            cleaned = strip_jp.clean(after)
            if destination.exists():
                strip_jp.reject_translation_loss(read(destination), cleaned, destination)
            planned[destination] = cleaned

    fixes_path = ROOT/'work/glossary/name_fixes.json'
    old_fixes = read(fixes_path)
    new_fixes = copy.deepcopy(old_fixes)
    new_fixes['names'] = {k: burning(v) for k,v in old_fixes['names'].items()}
    new_fixes['names'].update(GOD)
    stage(fixes_path, old_fixes, new_fixes)
    overrides_path = ROOT/'work/translation/en/script/campaign_context_overrides.json'
    old_overrides = read(overrides_path)
    overrides = copy.deepcopy(old_overrides)
    by_location = {(o['stage'],o['full_id']):o for o in overrides['overrides']}
    # Normalization happens before guarded overrides during campaign assembly.
    for decision in overrides['overrides']:
        decision['expected_en'] = burning(decision['expected_en'])
        decision['en'] = burning(decision['en'])
    contributor_cache = {}
    changed_rows = []
    story_paths = campaign_sources()
    for path in story_paths:
        if not path.name.startswith('stage'):
            continue
        number = int(path.name[5:7])
        before = read(path)
        after = copy.deepcopy(before)
        for row in after['rows']:
            old = row['en']
            new, role = organization(number, row)
            new = burning(new)
            if new == old:
                if 'Hau Dragon' in old:
                    kept.append(dict(stage=number,id=row['id'],reason=role,english=old))
                continue
            row['en'] = new
            if row['kind'] in ('dialogue','thought'):
                _, lines, ok = textfit.fit_dialogue(row['speaker_en'],new,row['kind']=='thought')
                if not ok or max(native_line(line,font) for line in lines)>528:
                    default_lines = lines
                    lines = dual_lines(row,font)
                    normalize = lambda ls:' '.join(' '.join(ls).split())
                    assert normalize(lines)==normalize(default_lines),(number,row['id'])
                    english_key = campaign_dialogue_layout.key(row['speaker_en'],new,row['kind'])
                    if english_key not in layout_by_key:
                        layout = dict(english_key=english_key,speaker=row['speaker_en'],body=new,
                                      kind=row['kind'],lines=lines,psp_widths=list(map(textfit.px,lines)),
                                      ps2_widths=[native_line(line,font) for line in lines],
                                      line_limit=352,appearances=[])
                        layouts['rows'].append(layout)
                        layout_by_key[english_key]=layout
                        new_layout_keys.add(english_key)
                    layout_by_key[english_key]['appearances'].append([number,row['id']])
                    ok=len(lines)<=3 and max(map(textfit.px,lines))<=352
                widths = list(map(textfit.px,lines))
                native = [native_line(line,font) for line in lines]
                if not ok or max(native)>528:
                    failures.append(dict(stage=number,id=row['id'],english=new,psp=widths,ps2=native))
                checks.append(dict(stage=number,id=row['id'],psp=widths,ps2=native))
            else:
                widths = list(map(textfit.px,new.split('@')))
                if max(widths)>352:
                    failures.append(dict(stage=number,id=row['id'],english=new,psp=widths))
            key = number,row['id']
            decision = by_location.get(key)
            if decision is None:
                decision = dict(stage=number,full_id=row['id'],expected_owner=copy.deepcopy(row['translation_owner']),
                                expected_jp=row['jp'],expected_en=burning(old),en=new,reason=REASON)
                overrides['overrides'].append(decision)
                by_location[key] = decision
            else:
                assert decision['en'] == burning(old), key
                decision['en'] = new
                decision['reason'] += ' '+REASON
            # Reconstruct from the real contributor packet with new spelling
            # normalization, not from the already edited assembled row.
            owner = row['translation_owner']
            source = ROOT/owner['source']
            if source.name.endswith('_campaign.json'):
                source = source.with_name(source.stem+'_sol61medium_merged.json')
            if source not in contributor_cache:
                contributor_cache[source] = {r['id']:r for r in read(source)['rows']}
            contributor = contributor_cache[source][owner['id']]
            reconstructed = copy.deepcopy(row)
            reconstructed['en'] = contributor['en']
            for old_name,new_name in sorted(check_translation.contextual_name_fixes(row,new_fixes['names']).items(),key=lambda kv:len(kv[0]),reverse=True):
                reconstructed['en'] = re.sub(r'(?<![A-Za-z])'+re.escape(old_name)+r'(?![A-Za-z])',new_name,reconstructed['en'])
            reconstructed = campaign_context_overrides.apply_override(number,reconstructed,overrides['overrides'])
            assert reconstructed['en'] == new, (key,reconstructed['en'],new)
            row['notes'] = row.get('notes','')+' '+REASON
            edits.append(dict(stage=number,id=row['id'],before=old,after=new,role=role,
                              source_sha256=hashlib.sha256(row['jp'].encode('utf8')).hexdigest()))
            changed_rows.append((number,row))
        if before != after:
            after['context_review']['fingerprint'] = fingerprint(after['rows'])
            after['context_review']['note'] += ' '+DATE+': Approved Burning/Tekkoryu terminology; guarded source reconstruction checked.'
            stage(path,before,after,safe=True)
    stage(overrides_path,old_overrides,overrides,safe=True)
    stage(layouts_path,old_layouts,layouts)

    library_checks = []
    for name in ('library.json','library_A.json','library_B.json','library_C.json','library_D.json'):
        path = ROOT/'work/translation/en'/name
        before = read(path)
        after = fields(before,{'en','name_en'},burning)
        def visit(obj):
            if isinstance(obj,dict):
                if isinstance(obj.get('en'),str) and 'Hau Dragon' in obj['en']:
                    text = obj['en']
                    if obj['entry']==267 and '鉄甲龍' in obj.get('jp',''):
                        obj['en'] = text.replace('The 20-year-old emperor of Hau Dragon','The 20-year-old emperor of Tekkoryu').replace('Hau Dragon, known by the nickname Hau Dragon','Tekkoryu, also known as Hau Dragon')
                    else:
                        assert '鉄甲龍' in obj.get('jp','') or 'ハウドラゴン' in obj.get('jp','')
                        obj['en'] = text.replace('Hau Dragon','Tekkoryu')
                for value in obj.values():
                    if isinstance(value,(list,dict)):
                        visit(value)
            elif isinstance(obj,list):
                for value in obj:visit(value)
        visit(after)
        if name=='library.json':
            for group in ('units','pilots'):
                for key,row in after[group].items():
                    if row==before[group][key]:continue
                    lines=insert_text.wrap(insert_text.clean(row['en']),496)
                    widths=list(map(textfit.px,lines))
                    if len(lines)>25 or max(widths)>496:failures.append(dict(library=group,id=key,lines=len(lines),width=max(widths)))
                    library_checks.append(dict(group=group,id=int(key),lines=len(lines),width=max(widths)))
        stage(path,before,after,safe=True)

    names_path=ROOT/'work/translation/en/static2/names.json'
    names_before=read(names_path)
    names_after={k:burning(v) if isinstance(v,str) else v for k,v in names_before.items()}
    stage(names_path,names_before,names_after)
    planned[names_path.with_name('names.en.json')]=names_after
    protected_names=[k for k,v in names_before.items() if isinstance(v,str) and 'God' in v and burning(v)==v]
    assert all(names_before[k]==names_after[k] for k in protected_names)
    for name in ('descriptions.json','scenario.json'):
        path=ROOT/'work/translation/en/static2'/name
        before=read(path)
        def strings(x):
            if isinstance(x,str):return burning(x).replace('Tekkoryu Fortress','Hau Dragon Fortress')
            if isinstance(x,list):return [strings(v) for v in x]
            if isinstance(x,dict):return {k:strings(v) for k,v in x.items()}
            return x
        stage(path,before,strings(before))
    for name in ('boot_text.json','textures.json','battle_banners.en.json'):
        path=ROOT/'work/translation/en/ui'/name
        before=read(path)
        after=fields(before,{'en','english','text'},burning)
        if name=='boot_text.json':after=strings(after)
        if name=='battle_banners.en.json':
            row=next(r for r in after['regions'] if r['id']=='god_shadow')
            row['previous_texts']=['God Shadow']
            row['term_source']='User Burning Gundam terminology decision 2026-11-26'
        stage(path,before,after)

    quote_checks=[]
    meta=read(ROOT/'work/source/battle/unique.json')
    for path in sorted((ROOT/'work/translation/en/battle').glob('batch_[0-9][0-9].en.json')):
        before=read(path);after=copy.deepcopy(before)
        for row in after['rows']:
            old=row['en'];new=burning(old)
            if row['id'] in GOD_QUOTES:new=re.sub(r'\bGod\b','Burning',new)
            if 'Hau Dragon' in new:new=new.replace('the Hau Dragon','Tekkoryu').replace('Hau Dragon','Tekkoryu')
            if new==old:continue
            row['en']=new;m=meta[row['id']];lines,ok=battle_quotes.fit(new,m['open'],m['close'])
            native=[native_line(line,font) for line in lines]
            if not ok or max(native)>528:failures.append(dict(quote=row['id'],english=new,psp=list(map(textfit.px,lines)),ps2=native))
            quote_checks.append(dict(id=row['id'],before=old,after=new,psp=list(map(textfit.px,lines)),ps2=native))
        stage(path,before,after)

    for name in ('glossary.json','glossary_A.json','glossary_B.json','glossary_C.json','glossary_D.json'):
        path=ROOT/'work/glossary'/name;before=read(path)
        after=fields(before,{'en','notes','position'},burning)
        def glossary_org(x):
            if isinstance(x,dict):
                if x.get('jp')=='鉄甲龍' and x.get('category')=='organization':
                    x['en']='Tekkoryu';x['notes']=REASON
                elif x.get('jp')=='ハウドラゴン' and x.get('category')=='organization':
                    x['notes']='Hau Dragon is the spoken alias of the organization Tekkoryu; preserve this alias when explicitly named or contrasted. Non-organization names remain Hau Dragon.'
                for v in x.values():glossary_org(v)
            elif isinstance(x,list):
                for v in x:glossary_org(v)
        glossary_org(after);stage(path,before,after)
    path=ROOT/'work/glossary/do_not_touch.json';before=read(path);after=copy.deepcopy(before)
    after['names']=[burning(v) for v in after['names']]
    for value in sorted(set(GOD.values())|{'Tekkoryu','Hau Dragon'}):
        if value not in after['names']:after['names'].append(value)
    stage(path,before,after)
    path=ROOT/'work/glossary/decisions.json';before=read(path);after=copy.deepcopy(before)
    after['names']={k:burning(v) for k,v in after['names'].items()}
    after['names']['鉄甲龍']='Tekkoryu'
    after['names']['ハウドラゴン']='Hau Dragon'
    after['text_fixes']={k:burning(v) for k,v in after['text_fixes'].items()}
    after['text_fixes'].update(GOD)
    after['hau_dragon_display']=dict(date=DATE,en='Tekkoryu',scope='Organization only',
        non_organization='Hau Dragon',explicit_alias_exception='Preserve Hau Dragon when explicitly introducing or contrasting the spoken alias.',
        reason=REASON,supersedes='Organization-wide Hau Dragon decision of 2026-10-11')
    after['burning_gundam_20261126']=dict(date=DATE,terms=GOD,reason=REASON,
        source='https://gget.ggame.jp/en/titles/detail.php?t=tbrxu6ei',
        protected='Other series God techniques, ordinary religious references, Devil Gundam and all other pending editor naming choices.')
    stage(path,before,after)

    preview=dict(date=DATE,reason=REASON,story_edits=edits,retained_hau_dragon=kept,
                 story_checks=checks,library_checks=library_checks,quote_checks=quote_checks,
                 name_edits=[dict(id=int(k),before=names_before[k],after=names_after[k],width=textfit.px(names_after[k])) for k in names_before if names_before[k]!=names_after[k]],
                 protected_other_god_names=len(protected_names),planned_files=[p.relative_to(ROOT).as_posix() for p in planned],
                 new_layouts=len(new_layout_keys),
                 failures=failures,guarded_contributor_reconstruction_verified=True,
                 iso_rebuilt=False,release_created=False,live_proofreading_sheet_changed=False)
    save(OUT/'preview.json',preview)
    if failures:
        print(json.dumps(dict(failures=failures),ensure_ascii=False,indent=2))
        raise SystemExit('Resolve fit failures before applying.')
    if args.apply:
        save(OUT/'before.json',originals)
        for path,data in planned.items():save(path,data)
        for path in story_paths:
            if path in planned:
                findings=campaign_status.check_full(planned[path]['rows'])
                assert not findings,(path.name,findings)
        save(RECORD,preview)
    print(json.dumps(dict(applied=args.apply,story_edits=len(edits),retained_hau_dragon=len(kept),
                          library_entries=len(library_checks),battle_quotes=len(quote_checks),
                          names=preview['name_edits'],files=len(planned)),indent=2))


if __name__=='__main__':
    main()
