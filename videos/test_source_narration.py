import copy
import json
import hashlib
import subprocess
import sys
import unittest
import source_narration as n


class SourceNarrationTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(n.DATA.read_text())
        _,self.lesson,self.report,_ = n.load()

    def test_current_windows_and_caption_association(self):
        rows = n.validate(self.data,self.lesson,self.report)
        self.assertEqual(len(rows),19)
        self.assertEqual(sum(r['pause_seconds'] for r in rows),2)
        self.assertIn('other 80',rows[5]['caption'])
        self.assertIn('unchanged accuracy',rows[5]['speech'])
        self.assertIn('notebook source',rows[-2]['speech'])
        self.assertIn('No live lesson',rows[-1]['speech'])

    def test_wrong_reference_or_approval_rejected(self):
        for key,value in [('movie_sha256','0'*64),('audio_recorded',True),
                          ('publication_approved',True),('status','approved')]:
            data = copy.deepcopy(self.data);data[key] = value
            with self.subTest(key=key),self.assertRaises(ValueError):
                n.validate(data,self.lesson,self.report)

    def test_timing_and_speech_errors(self):
        for key,value in [('start',1),('pause_seconds',True),('pause_seconds',float('nan')),
                          ('pause_seconds',4),('speech','word '*30),('speech',''),
                          ('speech','injected | table'),('speech','line\nbreak')]:
            data = copy.deepcopy(self.data);data['cues'][0][key] = value
            with self.subTest(key=key,value=value),self.assertRaises(ValueError):
                n.validate(data,self.lesson,self.report)

    def test_shorthand_cannot_undercount_the_rehearsal_budget(self):
        bad = ('Use 100/90 for 1.11× overall.', 'Use 100 milliseconds.',
               'Use 1e3 samples.', 'A 20% share.', 'Use ½ the time.',
               'Use ١٠ milliseconds.', 'Use １０ milliseconds.',
               'Use x² operations.', 'Use x+y.', 'Use x=y.',
               'Use x÷y.', 'Use π here.', 'Pause… now.',
               'Curly apostrophe isn’t supported.', 'Read\tthis.',
               'Read\u200bthis.', 'Read\x00this.', '...')
        for speech in bad:
            data = copy.deepcopy(self.data);data['cues'][0]['speech'] = speech
            with self.subTest(speech=speech),self.assertRaises(ValueError):
                n.validate(data,self.lesson,self.report)

    def test_spelled_copy_and_existing_word_accounting(self):
        self.assertEqual(n.spoken_words("The model's real-time limit: one point two five."),
                         ['The',"model's",'real','time','limit','one','point','two','five'])
        rows = n.validate(self.data,self.lesson,self.report)
        self.assertEqual(sum(r['words'] for r in rows),154)
        self.assertAlmostEqual(max(r['rate'] for r in rows),146.66666666666666)
        # Captions keep their symbols; only speech is restricted.
        self.assertIn('2×',rows[0]['caption'])

    def test_generated_sheet_and_scope(self):
        text = n.document(self.data,self.lesson,self.report)
        self.assertEqual(n.OUTPUT.read_text(),text)
        self.assertIn('not applicable, not passed',text)
        self.assertIn('extra concurrent information',text)
        self.assertIn('No new render',text)
        self.assertEqual(sum(line.startswith('| ') for line in text.splitlines()),20)

    def test_check_cli_does_not_change_inputs_or_sheet(self):
        paths = [n.DATA,n.OUTPUT,n.ROOT/'fft-latency/NARRATION_SCRIPT.md',
                 n.ROOT/'fft-latency/source-only-review/fft-source-only-review.vtt']
        before = [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
        result = subprocess.run([sys.executable,str(n.ROOT/'source_narration.py'),'--check'],
                                check=True,capture_output=True,text=True)
        self.assertIn('no audio, sync or approval',result.stdout)
        self.assertEqual(before,[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths])


if __name__ == '__main__':
    unittest.main()
