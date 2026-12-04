import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Code"))
from temperature_model import (Y0, cable_case, events, ion, ref_membrane,
                               run, temperature_factor, vt)


class TemperatureModelTests(unittest.TestCase):
    def test_resting_state(self):
        self.assertLess(abs(ion(*Y0)), 1e-10)
        trajectory = run(6.3, 0.001, 10.0, 0.0, 10.0)
        np.testing.assert_allclose(trajectory, np.broadcast_to(Y0, trajectory.shape),
                                   atol=1e-8, rtol=0)

    def test_gating_kinetics(self):
        self.assertAlmostEqual(temperature_factor(37) / temperature_factor(27), 3)
        self.assertAlmostEqual(vt(0.0, 10.0), 10.0)

    def test_membrane_reference(self):
        for temperature, current in [(6.3, 10.0), (37.0, 90.0)]:
            with self.subTest(temperature=temperature):
                y = run(temperature, 0.001, 10.0, current, 10.0)
                reference = ref_membrane(temperature, current, 10.0, 10.0, 0.001)
                np.testing.assert_allclose(y[:, 0], reference[:, 0], atol=0.02, rtol=0)
                measured, _ = events(y, 0.001, current, 10.0)
                expected, _ = events(reference, 0.001, current, 10.0)
                np.testing.assert_allclose(measured, expected, atol=0.005, rtol=0)
                self.assertTrue(np.all((y[:, 1:] >= 0) & (y[:, 1:] <= 1)))

    def test_thermal_block(self):
        for temperature, lesion, expected in [(27.0, False, True), (28.0, False, True),
                                               (27.0, True, True), (28.0, True, False)]:
            with self.subTest(temperature=temperature, lesion=lesion):
                result, *_ = cable_case(temperature, load=2.4 if lesion else 1.0,
                                        leak=2.0 if lesion else 1.0, lesion=lesion)
                self.assertEqual(bool(result["propagated"]), expected)


if __name__ == "__main__":
    unittest.main()
