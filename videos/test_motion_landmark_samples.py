import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import motion_landmark_samples as samples


class MotionLandmarkTests(unittest.TestCase):
    def test_exact_selection_and_native_crop_geometry(self):
        rows=samples.landmarks(samples.source.lesson())
        self.assertEqual([r['frames'] for r in rows],[[503,504],[1031,1032],[1067,1068]])
        self.assertEqual([r['seconds'] for r in rows],['21','43','89/2'])
        for row in rows:
            x1,y1,x2,y2=row['crop']
            self.assertEqual(x2-x1,1156)
            self.assertTrue(0<=x1<x2<=1280 and 0<=y1<y2<=720)

    def test_nonframe_landmark_and_changed_cue_structure_rejected(self):
        data=copy.deepcopy(samples.source.lesson())
        data['scenes'][2]['transition_seconds']=3.01
        with self.assertRaises(ValueError): samples.landmarks(data)
        data=copy.deepcopy(samples.source.lesson())
        data['scenes'][4]['captions'].pop()
        with self.assertRaises(ValueError): samples.landmarks(data)

    def test_existing_output_rejected_before_media_access(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(samples,'verify') as verify:
            with self.assertRaises(FileExistsError): samples.sample(Path('unused.mp4'),Path(tmp))
            verify.assert_not_called()

    def test_changed_movie_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            movie=Path(tmp)/'fixture.mp4'; movie.write_bytes(b'fixture')
            out=Path(tmp)/'new'
            with patch.object(samples,'verify',return_value=dict(sha256='wrong',size_bytes=7)):
                with self.assertRaises(ValueError): samples.sample(movie,out)
            self.assertFalse(out.exists())

    def test_archived_receipt_and_sheet_identity(self):
        folder=samples.source.render.ROOT/'fft-latency/motion-landmarks'
        report=json.loads((folder/'report.json').read_text())
        self.assertEqual(report['sample_source_sha256'],samples.digest(Path(samples.__file__).read_bytes()))
        self.assertEqual(report['landmarks'],samples.landmarks(samples.source.lesson()))
        self.assertEqual([r['frame'] for r in report['samples']],[503,504,1031,1032,1067,1068])
        self.assertEqual(report['sheet']['sha256'],samples.digest((folder/'motion-landmarks.png').read_bytes()))
        self.assertEqual((report['sheet']['width'],report['sheet']['height']),(1156,1742))
        self.assertIs(report['sheet']['unscaled_crops'],True)
        self.assertEqual(report['pillow'],'12.3.0')
        self.assertIs(report['publication_approved'],False)
        self.assertNotIn('/workspace/',json.dumps(report))


if __name__=='__main__': unittest.main()
