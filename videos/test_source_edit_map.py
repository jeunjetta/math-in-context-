import copy
from fractions import Fraction
import hashlib
import json
import subprocess
import sys
import unittest

import source_edit_map as m


class SourceEditMapTests(unittest.TestCase):
    def setUp(self):
        _,self.lesson,self.report,_=m.load()
        self.data=m.build(self.lesson,self.report)

    def test_every_frame_has_one_caption_and_the_right_ending(self):
        self.assertEqual(len(self.data['scenes']),8)
        rows=self.data['cues'];self.assertEqual(len(rows),19)
        frames=[n for c in rows for n in range(c['start_frame'],c['end_frame_exclusive'])]
        self.assertEqual(frames,list(range(1920)))
        self.assertEqual((rows[-2]['start_frame'],rows[-1]['start_frame'],rows[-1]['end_frame_exclusive']),
                         (1680,1800,1920))
        self.assertIn('notebook source',rows[-2]['caption'])
        self.assertIn('No live lesson',rows[-1]['caption'])

    def test_panels_and_distinct_landmarks(self):
        panels=[(c['start_frame'],c['active_panel']) for c in self.data['cues'] if c['active_panel']]
        self.assertEqual(panels,[(1176,'Complexity'),(1248,'Stability'),(1320,'Latency'),(1392,'Readiness')])
        self.assertEqual([m['frame'] for m in self.data['source_markers']],[504,1032,1068])

    def test_exact_rational_boundaries_and_invalid_grid(self):
        self.assertEqual(m.frame_at(Fraction(7,3),24),56)
        self.assertEqual(m.frame_at(44.5,24),1068)
        for value,fps in ((True,24),(-1,24),(float('nan'),24),(float('inf'),24),
                          (Fraction(1,25),24),(0,True),(0,0),(0,23.976)):
            with self.subTest(value=value,fps=fps),self.assertRaises(ValueError):
                m.frame_at(value,fps)

    def test_bad_timeline_or_report_rejected(self):
        for field,value in (('start',1),('end',0),('captions',[])):
            lesson=copy.deepcopy(self.lesson);lesson['scenes'][0][field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):m.build(lesson,self.report)
        lesson=copy.deepcopy(self.lesson);lesson['scenes'][5]['cards'].pop()
        with self.assertRaises(ValueError):m.build(lesson,self.report)
        report=copy.deepcopy(self.report);report['publication_approved']=True
        with self.assertRaises(ValueError):m.build(self.lesson,report)

    def test_outputs_and_check_only_do_not_write(self):
        self.assertEqual(json.loads(m.JSON_PATH.read_text()),self.data)
        self.assertEqual(m.DOC_PATH.read_text(),m.document(self.data))
        self.assertIs(self.data['media_read_here'],False)
        self.assertIs(self.data['encoded_frames_verified_here'],False)
        paths=[m.JSON_PATH,m.DOC_PATH,m.FOLDER/'source-only-review/fft-source-only-review.vtt']
        before=[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
        result=subprocess.run([sys.executable,str(m.ROOT/'source_edit_map.py'),'--check'],
                              check=True,capture_output=True,text=True)
        self.assertIn('no encoded-media',result.stdout)
        self.assertEqual(before,[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths])


if __name__=='__main__':unittest.main()
