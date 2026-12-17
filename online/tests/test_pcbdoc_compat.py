"""Regression tests for PcbDoc parser compatibility fallbacks and failure reason mapping."""
import json
import re
import shutil
import struct
import subprocess
import tempfile
import unittest
from pathlib import Path
import sys

ONLINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ONLINE / 'analytics'))
from failure_store import REASONS


def _make_cfb(streams):
    """Build a minimal valid CFB v3 (512-byte sectors) container from {path: bytes}."""
    sec = 512
    # Split each path into storage + stream (e.g. 'Board6/Data')
    storages = {}
    for full, data in streams.items():
        st, name = full.split('/', 1)
        storages.setdefault(st, []).append((name, data))

    entries = [{'name': 'Root Entry', 'type': 5, 'data': b'', 'child': -1, 'left': -1, 'right': -1}]
    storage_indices = []
    for st, items in storages.items():
        st_idx = len(entries)
        storage_indices.append(st_idx)
        entries.append({'name': st, 'type': 1, 'data': b'', 'child': -1, 'left': -1, 'right': -1})
        child_indices = []
        for name, data in items:
            c_idx = len(entries)
            child_indices.append(c_idx)
            entries.append({'name': name, 'type': 2, 'data': data, 'child': -1, 'left': -1, 'right': -1})
        entries[st_idx]['child'] = child_indices[0]
        for i in range(len(child_indices) - 1):
            entries[child_indices[i]]['right'] = child_indices[i + 1]
    entries[0]['child'] = storage_indices[0]
    for i in range(len(storage_indices) - 1):
        entries[storage_indices[i]]['right'] = storage_indices[i + 1]

    # Allocate sectors: sector 0..fat_n-1 = FAT, next = directory sectors, then stream data
    # Keep every stream >= 4096 bytes so mini-stream is never used.
    stream_sectors = []
    data_chunks = []
    for e in entries:
        if e['type'] == 2:
            raw = e['data']
            padded_len = max(4096, ((len(raw) + sec - 1) // sec) * sec)
            e['size'] = len(raw)
            e['padded'] = raw + b'\x00' * (padded_len - len(raw))
            e['n_sec'] = padded_len // sec
        else:
            e['size'] = 0
            e['padded'] = b''
            e['n_sec'] = 0

    dir_sec_count = (len(entries) * 128 + sec - 1) // sec
    total_data_secs = sum(e['n_sec'] for e in entries)
    # 1 FAT sector holds 128 sector entries; easily enough for small synthetic boards.
    fat_sec_count = 1
    while fat_sec_count * 128 < fat_sec_count + dir_sec_count + total_data_secs:
        fat_sec_count += 1

    dir_start = fat_sec_count
    next_sec = dir_start + dir_sec_count
    fat = [0xFFFFFFFD] * fat_sec_count
    for i in range(dir_sec_count):
        fat.append(dir_start + i + 1 if i + 1 < dir_sec_count else 0xFFFFFFFE)

    data_bytes = bytearray()
    for e in entries:
        if e['type'] == 2:
            e['start'] = next_sec
            for i in range(e['n_sec']):
                fat.append(next_sec + i + 1 if i + 1 < e['n_sec'] else 0xFFFFFFFE)
            next_sec += e['n_sec']
            data_bytes.extend(e['padded'])
        else:
            e['start'] = 0xFFFFFFFE if e['type'] != 5 else 0xFFFFFFFE

    while len(fat) < fat_sec_count * 128:
        fat.append(0xFFFFFFFF)

    fat_bytes = struct.pack('<' + 'I' * len(fat), *fat)
    dir_bytes = bytearray()
    for e in entries:
        utf16 = e['name'].encode('utf-16le') + b'\x00\x00'
        name_field = utf16.ljust(64, b'\x00')
        entry = bytearray(128)
        entry[0:64] = name_field
        struct.pack_into('<H', entry, 64, len(utf16))
        entry[66] = e['type']
        entry[67] = 1  # black
        struct.pack_into('<iii', entry, 68, e['left'], e['right'], e['child'])
        struct.pack_into('<II', entry, 116, e['start'] & 0xFFFFFFFF, e['size'])
        dir_bytes.extend(entry)
    dir_bytes.extend(b'\x00' * (dir_sec_count * sec - len(dir_bytes)))

    header = bytearray(sec)
    header[0:8] = b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1'
    struct.pack_into('<HHHHHH', header, 24, 0x003E, 0x0003, 0xFFFE, 9, 6, 0)
    struct.pack_into('<IIIIII', header, 44, fat_sec_count, dir_start, 0, 0, 0xFFFFFFFE, 0)
    struct.pack_into('<II', header, 68, 0xFFFFFFFE, 0)
    difat = list(range(fat_sec_count)) + [0xFFFFFFFF] * (109 - fat_sec_count)
    struct.pack_into('<' + 'I' * 109, header, 76, *difat)

    return bytes(header) + fat_bytes + bytes(dir_bytes) + bytes(data_bytes)


def _prop_record(props):
    raw = ('|' + '|'.join(f'{k}={v}' for k, v in props.items()) + '|\x00').encode('ascii')
    return struct.pack('<I', len(raw)) + raw


def _block(data):
    return struct.pack('<I', len(data)) + data


def _pad_record(layer, ci, x_mm, y_mm, sx_mm, sy_mm, hole_mm=0.0, shape=1, name='1', ex=b''):
    # 1 mm = 1000000 / 2.54 internal units (10000 units per mil, 1 mil = 0.0254 mm)
    u = lambda mm: int(round(mm / 0.0254 * 10000))
    main = bytearray(114)
    main[0] = layer
    struct.pack_into('<H', main, 7, ci)
    struct.pack_into('<ii', main, 13, u(x_mm), u(y_mm))
    # Top/Mid/Bot sizes at 21, 29, 37
    for off in (21, 29, 37):
        struct.pack_into('<ii', main, off, u(sx_mm), u(sy_mm))
    struct.pack_into('<i', main, 45, u(hole_mm))
    main[49] = shape
    main[50] = shape
    main[51] = shape
    struct.pack_into('<d', main, 52, 0.0)
    name_bytes = name.encode('ascii')
    subs = [
        bytes([len(name_bytes)]) + name_bytes,
        b'', b'', b'',
        bytes(main),
        ex,
    ]
    return b'\x02' + b''.join(_block(s) for s in subs)


def _text_record(layer, ci, text, body_len=123):
    u = lambda mm: int(round(mm / 0.0254 * 10000))
    body = bytearray(body_len)
    body[0] = layer
    struct.pack_into('<H', body, 7, ci)
    struct.pack_into('<ii', body, 13, u(5.0), u(5.0))
    struct.pack_into('<i', body, 21, u(1.0))
    struct.pack_into('<d', body, 27, 0.0)
    struct.pack_into('<i', body, 36, u(0.15))
    body[41] = 1  # designator
    if body_len >= 119:
        struct.pack_into('<I', body, 115, 0xFFFFFFFF)
    tb = text.encode('ascii')
    return b'\x05' + _block(bytes(body)) + _block(tb)


def _extract_worker():
    src = (ONLINE / 'src' / 'index' / '00-board-import.js').read_text(encoding='utf-8')
    m = re.search(r'const WORKER_SOURCE=("(?:\\.|[^"\\])*");', src)
    assert m, 'WORKER_SOURCE not found'
    return json.loads(m.group(1))


class PcbDocCompatTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'node is required to execute JS parser tests')
    def test_synthetic_pcbdoc_tolerates_non_copper_pads_and_legacy_records(self):
        board_data = _prop_record({
            'DATE': '2026-12-17',
            'VX0': '0mm', 'VY0': '0mm', 'KIND0': '0',
            'VX1': '20mm', 'VY1': '0mm', 'KIND1': '0',
            'VX2': '20mm', 'VY2': '10mm', 'KIND2': '0',
            'VX3': '0mm', 'VY3': '10mm', 'KIND3': '0',
        })
        comp_data = (
            _prop_record({'SOURCEDESIGNATOR': 'TP1', 'COMMENT': 'TP', 'PATTERN': 'TP', 'LAYER': 'TOP', 'X': '5mm', 'Y': '5mm', 'ROTATION': '0'})
            + _prop_record({'SOURCEDESIGNATOR': 'M1', 'COMMENT': 'MARK', 'PATTERN': 'MARK', 'LAYER': 'MECHANICAL1', 'X': '10mm', 'Y': '5mm', 'ROTATION': '0'})
        )
        # Include normal pad, layer 37/38 solder-mask pads, non-copper pad with drill,
        # short extended block (<596), unknown pad shape (7), oval overlay pad (33), zero-size dummy pad.
        short_ex = bytearray(280)
        short_ex[262] = 5  # unknown hole shape -> fallback circle
        pads = [
            _pad_record(1, 0, 5, 5, 1.5, 1.5, 0, 1, '1'),
            _pad_record(37, 0, 5, 5, 3.0, 3.0, 0, 1, ''),          # TopSolder opening
            _pad_record(38, 0, 5, 5, 3.0, 3.0, 0, 1, ''),          # BottomSolder opening
            _pad_record(57, 1, 10, 5, 2.0, 2.0, 1.2, 1, ''),       # Mechanical layer with hole -> hole_only
            _pad_record(1, 1, 12, 5, 1.0, 1.0, 0, 7, '2', bytes(short_ex)),  # unknown shape + short ex
            _pad_record(33, 65535, 8, 8, 2.0, 1.0, 0, 1, ''),      # oval silkscreen overlay pad
            _pad_record(1, 0, 6, 6, 0.0, 0.0, 0, 1, ''),           # zero-size dummy pad
        ]
        texts = [
            _text_record(33, 0, 'TP1', body_len=60),  # legacy < 123 bytes
        ]
        cfb = _make_cfb({
            'Board6/Header': struct.pack('<I', 1),
            'Board6/Data': board_data,
            'Components6/Header': struct.pack('<I', 2),
            'Components6/Data': comp_data,
            'Pads6/Header': struct.pack('<I', len(pads)),
            'Pads6/Data': b''.join(pads),
            'Texts6/Header': struct.pack('<I', len(texts)),
            'Texts6/Data': b''.join(texts),
        })

        worker_js = _extract_worker()
        harness = (
            "const fs=require('fs');const bytes=new Uint8Array(fs.readFileSync(process.argv[2]));"
            "let onMsg=null;global.self={postMessage(m){console.log(JSON.stringify(m));},set onmessage(f){onMsg=f;}};\n"
            + worker_js
            + "\n(async()=>{await onMsg({data:{id:1,bytes,filename:'synthetic.PcbDoc',options:{}}});})();\n"
        )
        with tempfile.TemporaryDirectory() as td:
            pcb_path = Path(td) / 'synthetic.PcbDoc'
            js_path = Path(td) / 'run.cjs'
            pcb_path.write_bytes(cfb)
            js_path.write_text(harness, encoding='utf-8')
            res = subprocess.run(['node', str(js_path), str(pcb_path)], capture_output=True, text=True, encoding='utf-8', timeout=15)
            self.assertEqual(res.returncode, 0, res.stderr)
            msg = json.loads(res.stdout.strip().splitlines()[-1])
            self.assertNotIn('error', msg, msg.get('error'))
            report = msg['result']['report']
            self.assertEqual(report['components'], 2)
            self.assertEqual(report['pads'], len(pads))
            self.assertEqual(report['front'], 2)
            self.assertEqual(report['back'], 0)
            self.assertEqual(report['holeOnlyPads'], 1)
            self.assertEqual(report['silkscreenPads'], 1)
            joined = '\n'.join(report['warnings'])
            self.assertIn('37、38', joined)
            self.assertIn('旧版文字记录', joined)
            self.assertIn('非常规焊盘形状', joined)

    @unittest.skipUnless(shutil.which('node'), 'node is required to execute JS failure classification tests')
    def test_failure_reason_classification_matches_backend_enum(self):
        src_08 = (ONLINE / 'src' / 'index' / '08-failures.js').read_text(encoding='utf-8')
        src_fc = (ONLINE / 'failure-capture.js').read_text(encoding='utf-8')
        self.assertEqual(src_08, src_fc, '08-failures.js and failure-capture.js should stay in sync')
        m = re.search(r'(function reason\(message\)\{[\s\S]*?\n \})', src_08)
        self.assertIsNotNone(m)
        cases = [
            ('不支持加密的 PCB ZIP', 'archive'),
            ('ZIP 使用了不支持的压缩方式', 'archive'),
            ('不支持的焊盘层 37', 'invalid_pad'),
            ('不支持的孔形状', 'invalid_pad'),
            ('不是 CFB 格式的 PcbDoc', 'unsupported'),
            ('请选择 PADS Layout 导出的 ASCII .asc；原生二进制 .pcb 暂不支持直接读取', 'unsupported'),
            ('专业版工程没有 PCB 文档', 'no_board'),
            ('线段记录过短', 'invalid_data'),
            ('不支持的图形记录 FOO', 'parser_error'),
        ]
        script = m.group(1) + '\nconst cases=' + json.dumps(cases, ensure_ascii=False) + ';\n' + (
            'for(const [msg,exp] of cases){const got=reason(msg);if(got!==exp){console.error(msg,got,exp);process.exit(1);}}\n'
            'console.log(JSON.stringify(cases.map(([m])=>reason(m))));\n'
        )
        res = subprocess.run(['node', '-e', script], capture_output=True, text=True, encoding='utf-8', timeout=10)
        self.assertEqual(res.returncode, 0, res.stderr)
        got_reasons = json.loads(res.stdout.strip())
        for r in got_reasons:
            self.assertIn(r, REASONS)

    @unittest.skipUnless(shutil.which('node'), 'node is required to execute JS parser tests')
    def test_large_radius_gentle_arc_uses_exact_edges_bbox(self):
        # 40x100 mm board with a gentle R=400mm arc along the top edge (span ~2 deg)
        # Previously inflated bbox to ~800x800 mm and caused ultra-thick border lines.
        board_data = _prop_record({
            'DATE': '2026-12-17',
            'VX0': '0mm', 'VY0': '0mm', 'KIND0': '0',
            'VX1': '40mm', 'VY1': '0mm', 'KIND1': '0',
            'VX2': '40mm', 'VY2': '100mm', 'KIND2': '1',
            'CX2': '20mm', 'CY2': '-299.5mm', 'R2': '400mm', 'SA2': '87.13', 'EA2': '92.87',
            'VX3': '0mm', 'VY3': '100mm', 'KIND3': '0',
        })
        comp_data = _prop_record({'SOURCEDESIGNATOR': 'R1', 'COMMENT': '10K', 'PATTERN': '0603', 'LAYER': 'TOP', 'X': '20mm', 'Y': '50mm', 'ROTATION': '0'})
        pads = [_pad_record(1, 0, 20, 50, 1.0, 1.0, 0, 2, '1')]
        cfb = _make_cfb({
            'Board6/Header': struct.pack('<I', 1),
            'Board6/Data': board_data,
            'Components6/Header': struct.pack('<I', 1),
            'Components6/Data': comp_data,
            'Pads6/Header': struct.pack('<I', 1),
            'Pads6/Data': b''.join(pads),
        })
        worker_js = _extract_worker()
        harness = (
            "const fs=require('fs');const bytes=new Uint8Array(fs.readFileSync(process.argv[2]));"
            "let onMsg=null;global.self={postMessage(m){console.log(JSON.stringify(m));},set onmessage(f){onMsg=f;}};\n"
            + worker_js
            + "\n(async()=>{await onMsg({data:{id:1,bytes,filename:'arc-board.PcbDoc',options:{}}});})();\n"
        )
        with tempfile.TemporaryDirectory() as td:
            pcb_path = Path(td) / 'arc-board.PcbDoc'
            js_path = Path(td) / 'run.cjs'
            pcb_path.write_bytes(cfb)
            js_path.write_text(harness, encoding='utf-8')
            res = subprocess.run(['node', str(js_path), str(pcb_path)], capture_output=True, text=True, encoding='utf-8', timeout=15)
            self.assertEqual(res.returncode, 0, res.stderr)
            msg = json.loads(res.stdout.strip().splitlines()[-1])
            self.assertNotIn('error', msg, msg.get('error'))
            report = msg['result']['report']
            self.assertLess(report['widthMM'], 45.0)
            self.assertLess(report['heightMM'], 105.0)

    def test_built_index_contains_antiflash_and_sticky_bom_toolbar(self):
        html = (ONLINE / 'index.html').read_text(encoding='utf-8')
        self.assertIn('id="appearance-boot"', html)
        self.assertIn('appearance-booting', html)
        self.assertLess(html.index('data-theme="harmony-glass"'), html.index('<header>'))
        self.assertLess(html.index('id="appearance-boot"'), html.index('<header>'))
        self.assertIn('--bom-search-top', html)
        self.assertIn('canvasdict.transform.s * canvasdict.transform.zoom', html)
        self.assertIn('7 天到期即禁止访问并自动清理', html)


if __name__ == '__main__':
    unittest.main()
