import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from PIL import ImageColor

import companion_figure as f


class CompanionFigureTests(unittest.TestCase):
    def setUp(self):
        _,self.lesson,self.report,_=f.load()
        self.copy=json.loads(f.COPY.read_text())

    def test_exact_equal_scale_and_unchanged_other_work(self):
        bars=f.geometry(self.lesson)
        self.assertEqual([(r['first'],r['other'],r['total']) for r in bars],
                         [(200,800,1000),(100,800,900)])
        image,_,boxes=f.render(self.lesson,self.copy)
        for row in bars:
            self.assertEqual(image.getpixel((80,row['y'])),ImageColor.getrgb(f.CYAN))
            self.assertEqual(image.getpixel((80+row['first'],row['y'])),ImageColor.getrgb(f.AMBER))
            self.assertEqual(image.getpixel((80+row['total'],row['y'])),ImageColor.getrgb(f.BG))
        self.assertTrue(all(b['size']>=24 for b in boxes))

    def test_alt_and_result_are_model_derived_with_assumptions(self):
        words=f.resolve(self.lesson,self.copy)
        self.assertIn('100 / 90 ≈ 1.11×, not 2×',words['gain'])
        self.assertEqual(words['saved'],'10 ms saved · 10% less elapsed time')
        for phrase in ('20 ms','80 ms','100 ms','10 ms','90 ms','10%',
                       'same time scale','same accuracy','no added overhead','no grid readiness'):
            self.assertIn(phrase,words['alt'])

    def test_refuses_nonintegral_geometry_and_overflow(self):
        lesson=copy.deepcopy(self.lesson);lesson['baseline_ms']=300
        with self.assertRaisesRegex(ValueError,'integer-pixel'):f.geometry(lesson)
        self.copy['title']='overflow '*100
        with self.assertRaises(ValueError):f.render(self.lesson,self.copy)

    def test_nonhalving_scenarios_rejected_before_copy_or_pixels(self):
        for gain in (1.25,1.6,4):
            lesson=copy.deepcopy(self.lesson);lesson['kernel_speedup']=gain
            with self.subTest(gain=gain),patch.object(f.Image,'new') as allocate:
                for action in (lambda:f.geometry(lesson),
                               lambda:f.resolve(lesson,self.copy),
                               lambda:f.render(lesson,self.copy)):
                    with self.assertRaisesRegex(ValueError,'kernel_speedup=2'):action()
                allocate.assert_not_called()

    def test_nonhalving_export_does_not_create_destination(self):
        lesson=copy.deepcopy(self.lesson);lesson['kernel_speedup']=1.25
        with tempfile.TemporaryDirectory() as folder:
            out=Path(folder)/'parent'/'new'
            with patch.object(f,'load',return_value=(None,lesson,self.report,None)):
                with self.assertRaisesRegex(ValueError,'kernel_speedup=2'):f.export(out)
            self.assertFalse(out.parent.exists())

    def test_article_uses_generated_alt_after_prediction_and_answer(self):
        article=(f.ROOT/'fft-latency/SOURCE_COMPANION_DRAFT.md').read_text()
        alt=f.resolve(self.lesson,self.copy)['alt']
        self.assertIn('!['+alt+'](companion-figure/figure-1280.png)',article)
        self.assertLess(article.index('Predict before reading on'),article.index('!['))
        self.assertLess(article.index('<!-- END MODEL CHECKED EXAMPLE -->'),article.index('!['))

    def test_export_reproduction_no_overwrite_and_identity(self):
        committed=f.ROOT/'fft-latency/companion-figure'
        with tempfile.TemporaryDirectory() as folder:
            out=Path(folder)/'new';f.export(out)
            for name in ('figure-1280.png','figure-640.png','alt.txt','report.json'):
                self.assertEqual((out/name).read_bytes(),(committed/name).read_bytes())
            report=json.loads((out/'report.json').read_text())
            self.assertIs(report['publication_approved'],False)
            self.assertIs(report['media_opened'],False)
            self.assertEqual(report['reference_movie_sha256'],self.report['sha256'])
            for name,digest in report['output_sha256'].items():
                self.assertEqual(hashlib.sha256((out/name).read_bytes()).hexdigest(),digest)
            with self.assertRaises(FileExistsError):f.export(out)


if __name__=='__main__':unittest.main()
