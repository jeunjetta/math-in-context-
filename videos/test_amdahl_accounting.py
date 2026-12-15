"""Exact synthetic elapsed-time mapping; not historical/hardware validation."""
from fractions import Fraction as Q
import unittest

from lesson_model import metrics


class AmdahlAccountingTests(unittest.TestCase):
    def test_pilot_and_unchanged_share_mapping(self):
        m = metrics(dict(baseline_ms=100,fourier_ms=20,kernel_speedup=2))
        self.assertEqual(m['fraction'],Q(1,5))
        self.assertEqual(m['new_total'],90)
        self.assertEqual(m['overall_gain'],Q(10,9))
        self.assertEqual(m['ceiling_gain'],Q(5,4))
        self.assertNotEqual(m['fraction'],Q(4,5))

    def test_exact_interior_mapping_and_unit_rescaling(self):
        cases = 0
        for baseline in (10,100,1000):
            for share_tenths in range(1,10):
                for k in (2,3,10,20):
                    step = baseline*share_tenths//10
                    m = metrics(dict(baseline_ms=baseline,fourier_ms=step,kernel_speedup=k))
                    f = Q(share_tenths,10); s = 1-f
                    gain = 1/(1-f+f/k)
                    self.assertEqual(m['overall_gain'],gain)
                    self.assertEqual(gain,1/(s+(1-s)/k))
                    self.assertEqual(m['new_total'],baseline*(1-f+f/k))
                    self.assertLess(1,gain)
                    self.assertLess(gain,k)
                    self.assertLess(gain,m['ceiling_gain'])
                    scaled = metrics(dict(baseline_ms=10*baseline,fourier_ms=10*step,kernel_speedup=k))
                    for key in ('fraction','overall_gain','ceiling_gain'):
                        self.assertEqual(scaled[key],m[key])
                    self.assertEqual(scaled['new_total'],10*m['new_total'])
                    cases += 1
        self.assertEqual(cases,108)

    def test_wider_algebra_does_not_expand_renderer_contract(self):
        for step,k in ((0,2),(100,2),(20,1)):
            with self.subTest(step=step,k=k),self.assertRaises(ValueError):
                metrics(dict(baseline_ms=100,fourier_ms=step,kernel_speedup=k))


if __name__ == '__main__':
    unittest.main()
