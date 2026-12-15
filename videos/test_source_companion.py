"""Literal companion/identity drift checks; not editorial or publication approval."""
from pathlib import Path
import unittest

from descriptive_transcript import load
from lesson_model import metrics, compact

ROOT = Path(__file__).resolve().parent


class SourceCompanionTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT/'fft-latency/SOURCE_COMPANION_DRAFT.md').read_text()
        self.article = self.text.split('<!-- BEGIN ARTICLE -->',1)[1].split('<!-- END ARTICLE -->',1)[0]
        _,self.lesson,self.report,_ = load()

    def test_exact_review_identity_and_no_approval(self):
        header = self.text.split('<!-- BEGIN ARTICLE -->',1)[0]
        self.assertIn(self.report['filename'],header)
        self.assertIn(self.report['sha256'],header)
        self.assertIn('NOT APPROVED FOR PUBLICATION',header)
        self.assertIn('unadopted',header)
        self.assertIn('No post has been created or published',header)
        self.assertIs(self.report['publication_approved'],False)
        self.assertNotIn('- [x]',self.text)

    def test_exact_model_block(self):
        m = metrics(self.lesson)
        block = self.article.split('<!-- BEGIN MODEL CHECKED EXAMPLE -->',1)[1].split('<!-- END MODEL CHECKED EXAMPLE -->',1)[0]
        for label,left,right in (('Fourier computation','fourier','new_fourier'),
                                 ('Other work','other','other'),
                                 ('End-to-end total','baseline','new_total')):
            self.assertIn(f"| {label} | {compact(m[left])} ms | {compact(m[right])} ms |",block)
        self.assertIn(f"**{compact(m['saved'])} ms**",block)
        self.assertIn(f"**{compact(m['baseline'])} / {compact(m['new_total'])} ≈ {float(m['overall_gain']):.2f}×**",block)
        self.assertIn(f"**{compact(m['baseline'])} / {compact(m['other'])} = {float(m['ceiling_gain']):.2f}×**",block)

    def test_source_only_cta_and_scope_are_in_reader_copy(self):
        flat = ' '.join(self.article.split())
        for phrase in ('synthetic example', 'not a benchmark', 'sequential work',
                       'unchanged accuracy', 'unchanged other work', 'no added overhead',
                       'Arithmetic complexity', 'Numerical stability', 'End-to-end latency',
                       'Real-time readiness', 'not a live interactive lesson',
                       'no new FFT', 'Those links are not mathematical equivalences'):
            self.assertIn(phrase,flat)
        self.assertEqual(self.article.count('ADD_APPROVED_VIDEO_URL_BEFORE_PUBLICATION'),1)
        self.assertNotIn('ADD_VERIFIED_LESSON_URL_BEFORE_PUBLICATION',self.text)
        self.assertNotIn('Try the interactive lesson',self.article)
        self.assertNotIn('<iframe',self.text)

    def test_public_source_links_and_no_private_destination(self):
        for url in (
            'https://github.com/jeunjetta/math-in-context-/blob/7905dc2b30ad9c05436f4db4a03d9cfe34224ffc/apps/fft_and_latency.py',
            'https://doi.org/10.1145/1465482.1465560',
            'https://fftw.org/accuracy/comments.html',
            'https://www.3blue1brown.com/lessons/fourier-transforms/'):
            self.assertIn(url,self.article)
        for marker in ('chatgpt.com/library','libfile_','file://','.github.io'):
            self.assertNotIn(marker,self.text)


if __name__ == '__main__':
    unittest.main()
