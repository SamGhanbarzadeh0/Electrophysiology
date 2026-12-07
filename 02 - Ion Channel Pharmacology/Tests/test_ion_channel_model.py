import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Code"))
import ion_channel_model as hh


class MembraneTests(unittest.TestCase):
    def test_rest_equilibrium(self):
        self.assertLess(abs(hh.rest_current(hh.VREST)), 1e-9)
        np.testing.assert_allclose(hh.rhs(*hh.REST, 0., 0., 0., False), 0., atol=1e-9)

    def test_calibration(self):
        np.testing.assert_allclose([hh.factor(hh.x10), hh.factor(hh.x50)], [2., 5.], atol=1e-12)

    def test_control_and_ttx(self):
        control = hh.metrics(*hh.step((0., 0., False)))
        ttx = hh.metrics(*hh.step(hh.params("TTX", 1.)))
        self.assertEqual(control["spikes"], 7)
        self.assertEqual(ttx["spikes"], 1)

    def test_potassium_block_equivalence(self):
        _, tea = hh.step(hh.params("TEA", 1.))
        _, ap = hh.step(hh.params("4-AP", 1.))
        np.testing.assert_array_equal(tea, ap)

    def test_passive_crossing(self):
        args = (hh.REST, round(hh.DUR / hh.DT), 50., 1., 1., False, hh.DT)
        self.assertTrue(hh.fires(*args, False))
        self.assertFalse(hh.fires(*args, True))

    def test_reference(self):
        p = hh.params("Lidocaine", 0.1)
        t, y = hh.step(p)
        ref = hh.reference(p)(t)
        s = hh.crossing(t, y[:, 0])
        sr = hh.crossing(t, ref[:, 0])
        self.assertEqual(len(s), len(sr))
        self.assertLess(np.max(np.abs(s - sr)), 0.15)


if __name__ == "__main__":
    unittest.main()
