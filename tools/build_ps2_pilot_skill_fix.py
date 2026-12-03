"""Build a local PS2 executable-only repair from a verified baseline."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import struct

import pycdlib

from build_ps2_dialogue import directory_position
from build_ps2_font import digest_file, write_udf_record
from fix_ps2_pilot_skill_prompt import patch
import title_footer
from verify_ps2_pilot_skill_prompt import verify


ROOT = Path(__file__).resolve().parents[1]
BASELINE = '0.9.5'
ELF = '/SLPS_253.45;1'


def build(version, screen_layout=False):
    source_version = '0.9.6' if screen_layout else BASELINE
    assert title_footer.version_key(version) > title_footer.version_key(source_version)
    kind = 'screen_layout' if screen_layout else 'pilot_skill'
    output = ROOT / f'work/output/SRWMX_PS2_EN_{version}_{kind}_test.iso'
    evidence = ROOT / f'work/build/ps2/{kind}_{version}'
    assert not output.exists() and not evidence.exists(), 'Preserve existing test builds'
    if screen_layout:
        reference = ROOT / f'work/build/ps2/pilot_skill_{source_version}'
        previous = json.loads((reference / 'verification.json').read_text())
        source = ROOT / previous['output']
        expected_source_sha = previous['target_sha256']
    else:
        reference = ROOT / f'work/build/ps2/hardware_forecast_probe_{BASELINE}'
        source = ROOT / f'work/output/SRWMX_PS2_EN_{BASELINE}.iso'
        manifest = json.loads((ROOT / f'work/output/release-v{BASELINE}/BUILD-MANIFEST.json').read_text())
        public = next(row for row in manifest['patches'] if row['edition'] == 'SLPS-25345'
                      and row['source_version'] == 'original')
        expected_source_sha = public['target_sha256']
    metadata = json.loads((reference / 'patch.json').read_text())
    disc = pycdlib.PyCdlib()
    disc.open(str(source))
    try:
        with disc.open_file_from_iso(iso_path=ELF) as stream:
            baseline = stream.read()
        assert title_footer.sha(baseline) == metadata['target_sha256']
        if screen_layout:
            from fix_ps2_screen_layout import patch as patch_layout
            from verify_ps2_screen_layout import verify as verify_layout
            target, metadata, fix = patch_layout(baseline, metadata)
            with disc.open_file_from_iso(iso_path='/DATA/FIX00.DAT;1') as stream:
                resources = stream.read()
        else:
            target, metadata, fix = patch(baseline, metadata)
        target, footer = title_footer.patch(target, 'PS2', version)
        metadata['target_sha256'] = title_footer.sha(target)
        if screen_layout:
            execution = verify_layout(baseline, target, fix, resources)
            earlier = ROOT / f'work/build/ps2/hardware_forecast_probe_{BASELINE}/SLPS_253.45'
            execution['skill_confirmation'] = verify(earlier.read_bytes(), target)
            print(f"Passed Level Up drawing, {len(execution['parts_names'])} Parts name cases, "
                  "and the previous skill purchase regressions.", flush=True)
        else:
            execution = verify(baseline, target)
            print(f"Passed {len(execution['cases'])} native skill confirmation cases.", flush=True)

        record = disc.get_record(iso_path=ELF)
        start = record.extent_location() * 2048
        assert len(target) > len(baseline)
        assert (len(target) + 2047) // 2048 == (len(baseline) + 2047) // 2048
        # Only existing executable sectors and their directory lengths change.
        iso_directory = directory_position(disc, source, ELF)
        udf_entry = disc.get_record(udf_path='/SLPS_253.45')
        directory_size = max(iso_directory + 34, (udf_entry.extent_location() + 1) * 2048)
        assert directory_size <= start
        with source.open('rb') as stream:
            header = io.BytesIO(stream.read(directory_size))
            stream.seek(start + len(baseline))
            assert stream.read(len(target) - len(baseline)) == bytes(len(target) - len(baseline))
        header.seek(iso_directory + 10)
        header.write(struct.pack('<I', len(target)) + struct.pack('>I', len(target)))
        udf_entry.set_data_length(len(target))
        udf_entry.log_block_recorded = (len(target) + 2047) // 2048
        write_udf_record(header, udf_entry)
        edited_header = header.getvalue()
        cursor = 0
        spans = [(164, 172), *fix['byte_ranges'], *footer['byte_ranges']]
        for begin, end in sorted(spans, key=lambda span: span[0]):
            assert baseline[cursor:begin] == target[cursor:begin]
            cursor = end
        assert baseline[cursor:] == target[cursor:len(baseline)]

        source_sha = hashlib.sha256()
        target_sha = hashlib.sha256()
        offset = 0
        staging = output.with_suffix('.partial')
        print('Writing the PS2 test ISO.', flush=True)
        with source.open('rb') as src, staging.open('xb') as dst:
            for original in iter(lambda: src.read(8 * 1024 * 1024), b''):
                source_sha.update(original)
                chunk = bytearray(original)
                for place, data in ((0, edited_header), (start, target)):
                    begin = max(offset, place)
                    end = min(offset + len(chunk), place + len(data))
                    if begin < end:
                        chunk[begin - offset:end - offset] = data[begin - place:end - place]
                target_sha.update(chunk)
                dst.write(chunk)
                offset += len(chunk)
        assert source_sha.hexdigest() == expected_source_sha
        assert offset == source.stat().st_size == staging.stat().st_size
        assert digest_file(staging) == target_sha.hexdigest()
        readback = pycdlib.PyCdlib()
        readback.open(str(staging))
        try:
            with readback.open_file_from_iso(iso_path=ELF) as stream:
                assert stream.read() == target
            with readback.open_file_from_iso(udf_path='/SLPS_253.45') as stream:
                assert stream.read() == target
        finally:
            readback.close()
        title = title_footer.verify_iso(staging, 'PS2', version)
        staging.rename(output)
        evidence.mkdir()
        (evidence / 'SLPS_253.45').write_bytes(target)
        report = dict(version=version, source_version=source_version, source=str(source.relative_to(ROOT)),
                      output=str(output.relative_to(ROOT)), source_sha256=source_sha.hexdigest(),
                      target_sha256=target_sha.hexdigest(), bytes=offset, footer=title, fix=fix,
                      native_execution=execution)
        for name, data in [('verification.json', report), ('patch.json', metadata)]:
            (evidence / name).write_text(json.dumps(data, indent=2) + '\n', encoding='utf8')
        print(output, target_sha.hexdigest(), flush=True)
    finally:
        disc.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version')
    parser.add_argument('--screen-layout', action='store_true')
    args = parser.parse_args()
    build(args.version, args.screen_layout)
