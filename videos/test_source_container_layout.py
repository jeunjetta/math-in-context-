import json
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

import source_container_layout as layout


def box(kind,payload=b'',extended=False,to_eof=False):
    if extended: return struct.pack('>I4sQ',1,kind,16+len(payload))+payload
    return struct.pack('>I4s',0 if to_eof else 8+len(payload),kind)+payload


class ContainerLayoutTests(unittest.TestCase):
    def test_top_level_boundaries_not_payload_substrings(self):
        prefix=box(b'ftyp',b'isom')
        late=prefix+box(b'mdat',b'fake moov word')+box(b'moov')
        self.assertFalse(layout.inspect(late)['moov_before_first_mdat'])
        early=prefix+box(b'moov')+box(b'free')+box(b'mdat',b'fake moof word')
        report=layout.inspect(early)
        self.assertTrue(report['moov_before_first_mdat'])
        self.assertFalse(report['top_level_moof_present'])
        self.assertEqual(report['top_level_bytes_accounted'],len(early))

    def test_extended_and_terminal_size_to_eof(self):
        data=box(b'ftyp')+box(b'moov',b'metadata',extended=True)+box(b'mdat',b'payload',to_eof=True)
        rows=layout.boxes(data)
        self.assertEqual(rows[1]['base_header_bytes'],16)
        self.assertTrue(rows[-1]['size_to_eof'])
        self.assertEqual(rows[-1]['offset']+rows[-1]['size'],len(data))

    def test_truncation_size_overrun_and_wrong_profile_rejected(self):
        for data in (b'x',struct.pack('>I4s',1,b'moov'),
                     struct.pack('>I4s',4,b'free'),struct.pack('>I4s',999,b'mdat'),
                     struct.pack('>I4sQ',1,b'moov',12)):
            with self.subTest(data=data),self.assertRaises(ValueError): layout.boxes(data)
        for data in (b'',box(b'ftyp'),box(b'moov')+box(b'mdat'),
                     box(b'ftyp')+box(b'moov')+box(b'moov')+box(b'mdat')):
            with self.subTest(data=data),self.assertRaises(ValueError): layout.inspect(data)

    def test_existing_receipt_stops_before_media_access(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'receipt.json';out.write_text('keep',encoding='utf-8')
            with patch('sys.argv',['layout','unused.mp4','--out',str(out)]),patch.object(layout,'audit') as audit:
                with self.assertRaises(FileExistsError): layout.main()
                audit.assert_not_called()
            self.assertEqual(out.read_text(),'keep')

    def test_archived_receipt_has_narrow_scope_and_current_source(self):
        import hashlib
        folder=Path(__file__).resolve().parent/'fft-latency/source-only-review'
        report=json.loads((folder/'container-layout-check-20261204.json').read_text())
        self.assertEqual(report['layout_source_sha256'],hashlib.sha256(Path(layout.__file__).read_bytes()).hexdigest())
        self.assertEqual([r['type'] for r in report['boxes']],['ftyp','moov','free','mdat'])
        self.assertTrue(report['moov_before_first_mdat'])
        self.assertFalse(report['top_level_moof_present'])
        self.assertEqual(report['top_level_bytes_accounted'],report['movie_bytes'])
        self.assertFalse(report['full_decode_performed'])
        self.assertIs(report['publication_approved'],False)
        self.assertNotIn('/workspace/',json.dumps(report))


if __name__=='__main__': unittest.main()
