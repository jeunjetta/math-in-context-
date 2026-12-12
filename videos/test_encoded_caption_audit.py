import tempfile
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
import warnings
from unittest.mock import patch
from PIL import Image
import encoded_caption_audit as audit


class EncodedCaptionTests(unittest.TestCase):
    def test_report_names_historical_reference_not_execution_commit(self):
        # Synthetic decoder fixture: verifies report assembly, NOT real media.
        im = Image.new('RGB',(1280,720),(10,17,28))
        im.paste((244,247,252),(90,600,110,620))
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = root/'fft-latency/source-only-review/render-report.json'
            manifest.parent.mkdir(parents=True)
            movie = root/'fixture.mp4'; movie.write_bytes(b'synthetic fixture')
            manifest.write_text(json.dumps(dict(sha256=audit.digest(movie.read_bytes()),
                                               size_bytes=movie.stat().st_size)))
            out = root/'new'
            with patch.object(audit.colors,'ROOT',root), \
                 patch.object(audit.colors,'audit'), \
                 patch.object(audit.source,'frame',return_value=im), \
                 patch.object(audit.subprocess,'run',return_value=SimpleNamespace(
                     stdout=im.tobytes()*len(audit.FRAMES))) as decoder, \
                 patch.object(audit.subprocess,'check_output',return_value='mock decoder; not executed\n'):
                report = audit.audit(movie,out)
                self.assertEqual(json.loads(json.dumps(report)),
                                 json.loads((out/'report.json').read_text()))
                self.assertEqual(report['reference_source_commit'],
                                 '053c1cacd2a9a0de25626ce41d7543fef59c35ef')
                self.assertNotIn('source_commit',report)
                self.assertEqual(report['script_sha256'],audit.colors.sha(audit.__file__))
                self.assertIs(report['publication_approved'],False)
                self.assertEqual(len(report['samples']),4)
                with self.assertRaises(FileExistsError): audit.audit(movie,out)
                self.assertEqual(decoder.call_count,1)

    def test_measure_avoids_deprecated_pixel_reads(self):
        ref = Image.new('RGB',(20,10),(10,17,28))
        for y in range(2,8):
            for x in range(2,8): ref.putpixel((x,y),(244,247,252))
        with warnings.catch_warnings(), patch.object(
                Image.Image,'getdata',side_effect=AssertionError('Deprecated pixel read')):
            warnings.simplefilter('error',DeprecationWarning)
            result = audit.measure(ref,ref)
        self.assertEqual(result['foreground_core_pixels'],16)
        self.assertAlmostEqual(result['conservative_core_ratio'],
                               audit.colors.ratio('#f4f7fc','#0a111c'))

    def test_exact_solid_cores_and_eroded_edge(self):
        im = Image.new('RGB',(20,10),(10,17,28))
        for y in range(2,8):
            for x in range(2,8): im.putpixel((x,y),(244,247,252))
        result = audit.measure(im,im)
        self.assertEqual(result['foreground_core_pixels'],16)
        self.assertAlmostEqual(result['conservative_core_ratio'],
                               audit.colors.ratio('#f4f7fc','#0a111c'))

    def test_missing_thin_core_and_bad_geometry_fail(self):
        im = Image.new('RGB',(10,10),(10,17,28))
        for y in range(10): im.putpixel((5,y),(244,247,252))
        with self.assertRaises(ValueError): audit.measure(im,im)
        with self.assertRaises(ValueError): audit.measure(im,im.convert('L'))
        with self.assertRaises(ValueError): audit.measure(im,im.resize((5,5)))

    def test_decoded_not_source_colors_drive_result(self):
        ref = Image.new('RGB',(20,10),(10,17,28))
        for y in range(2,8):
            for x in range(2,8): ref.putpixel((x,y),(244,247,252))
        decoded = ref.copy()
        for y in range(2,8):
            for x in range(2,8): decoded.putpixel((x,y),(100,100,100))
        self.assertLess(audit.measure(ref,decoded)['conservative_core_ratio'],
                        audit.measure(ref,ref)['conservative_core_ratio'])

    def test_wrong_movie_rejected_before_decode_or_output(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/'wrong.mp4'; path.write_bytes(b'wrong')
            out = Path(temp)/'out'
            with patch.object(audit.subprocess,'run') as run:
                with self.assertRaises(ValueError): audit.audit(path,out)
                run.assert_not_called()
            self.assertFalse(out.exists())


if __name__ == '__main__': unittest.main()
