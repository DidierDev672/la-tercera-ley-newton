import unittest
from organisms.rocket_sim import simulate_rocket
import numpy as np

class TestRocket(unittest.TestCase):
    def test_mass_decreases(self):
        t, mass, v, x = simulate_rocket(100.0, 1.0, 300.0, 10.0, dt=0.5)
        self.assertTrue(np.all(np.diff(mass) <= 0))  #! masa no aumenta