import copy
from fractions import Fraction
import hashlib
import json
import subprocess
import sys
import unittest

import source_edit_map as m
from test_source_srt import cues as sidecar_cues, VTT, SRT
import source_narration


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

    def test_committed_map_matches_both_plain_text_sidecars(self):
        # Independent integer-millisecond conversion, not the map's frame_at().
        committed=json.loads(m.JSON_PATH.read_text())
        expected=[(r['start_frame'],r['end_frame_exclusive'],r['caption'])
                  for r in committed['cues']]
        self.assertEqual(len(expected),19)
        for path,subrip in ((VTT,False),(SRT,True)):
            actual=[]
            for start,end,caption in sidecar_cues(path.read_text(encoding='utf-8'),subrip):
                for boundary in (start,end):
                    self.assertEqual(boundary*committed['fps']%1000,0)
                actual.append((start*committed['fps']//1000,
                               end*committed['fps']//1000,caption))
            with self.subTest(sidecar=path.name):
                self.assertEqual(actual,expected)

    def test_rehearsal_allocations_match_without_claiming_speech_sync(self):
        rehearsal=json.loads(source_narration.DATA.read_text())
        rows=source_narration.validate(rehearsal,self.lesson,self.report)
        self.assertEqual(len(rows),len(self.data['cues']))
        for reading,allocation in zip(self.data['cues'],rows):
            for source_key,map_key in (('start','start_frame'),('end','end_frame_exclusive')):
                exact=Fraction(str(allocation[source_key]))*self.data['fps']
                self.assertEqual(exact.denominator,1)
                self.assertEqual(exact.numerator,reading[map_key])
            self.assertEqual(allocation['caption'],reading['caption'])
        self.assertIs(rehearsal['audio_recorded'],False)
        self.assertIs(rehearsal['publication_approved'],False)
        self.assertEqual(self.report['media']['audio_streams'],0)
        # Speech is deliberately different copy; allocations are not observed timing.
        self.assertTrue(any(r['speech']!=r['caption'] for r in rows))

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
