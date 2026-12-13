"""Exact synthetic setup accounting, not timing/FFTW/learner validation."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from lesson_model import metrics

ROOT=Path(__file__).resolve().parent/'fft-latency'


class SetupCostTests(unittest.TestCase):
    def setUp(self):
        self.spec=json.loads((ROOT/'setup-cost-check.json').read_text())
        self.lesson=json.loads((ROOT/'lesson.json').read_text())
        self.doc=(ROOT/'SETUP_COST_CHECK.md').read_text()

    def test_scope_is_existing_unapproved_copy(self):
        report=json.loads((ROOT/'source-only-review/render-report.json').read_text())
        self.assertIs(self.spec['publication_approved'],False)
        self.assertEqual(self.spec['reference_movie_sha256'],report['sha256'])
        self.assertIs(report['publication_approved'],False)
        self.assertIn(self.spec['reference_source_commit'],self.doc)
        self.assertIn(self.spec['primary_source'],self.doc)
        self.assertIn('inside the batch timing region',self.spec['setup_charge'])
        self.assertIn('not a new cut',self.doc)

    def test_table_and_individual_durations_from_unchanged_model(self):
        base=metrics(self.lesson)['new_total']
        self.assertEqual(base,90)
        p=F(self.spec['setup_ms'])
        for row in self.spec['cases']:
            m=row['workloads'];self.assertIs(type(m),int);self.assertGreater(m,0)
            runs=[base+p]+[base]*(m-1)
            expected=dict(workloads=m,first_ms=runs[0],later_ms=base,
                          batch_ms=sum(runs),mean_ms=sum(runs)/m)
            self.assertEqual(row,expected)
            line='| '+' | '.join(str(expected[k]) for k in
                ('workloads','first_ms','later_ms','batch_ms','mean_ms'))+' |'
            self.assertIn(line,self.doc)
            if m>1:
                self.assertLess(row['mean_ms'],row['first_ms'])
                self.assertNotIn(row['mean_ms'],runs)

    def test_one_time_is_not_recurring_overhead(self):
        base=metrics(self.lesson)['new_total'];p=F(self.spec['setup_ms'])
        self.assertEqual(p+4*base,368)
        self.assertEqual(4*(p+base),392)
        for setup in map(F,(0,8,12)):
            for m in range(1,21):
                durations=[base+setup]+[base]*(m-1)
                self.assertEqual(sum(durations)/m,base+setup/m)
                self.assertEqual(durations[0],base+setup)
                self.assertEqual(10*sum(durations),10*setup+m*(10*base))
        # Improving the mean can coexist with a first run slower than baseline.
        self.assertGreater(base+12,metrics(self.lesson)['baseline'])
        self.assertLess(base+F(12,2),metrics(self.lesson)['baseline'])

    def test_concept_edges_and_limits_remain_explicit(self):
        self.assertEqual(self.spec['concept_edges'],[
            {'from':'compatible reuse','relation':'amortizes','to':'setup cost per workload'},
            {'from':'batch mean','relation':'does not determine','to':'first-workload latency'}])
        for phrase in ('not a worst-case latency measurement','none of',
                       'compatible configuration is an assumption','FFTW is not installed'):
            self.assertIn(phrase.lower(),' '.join(self.doc.lower().split()))


if __name__=='__main__': unittest.main()
