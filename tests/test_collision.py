import unittest
from molecules.body import Body
from organisms.collision_sim import  elastic_collision_1d, inelastic_collision_1d

class TestCollision(unittest.TestCase):
    def test_momentum_conserved_elastic(self):
        a = Body("A", 2.0,velocity=3.0)
        b = Body("B", 1.0, velocity=-1.0)
        p_before = a.momentum() + b.momentum()
        elastic_collision_1d(a, b)
        p_after = a.momentum() + b.momentum()
        self.assertAlmostEqual(p_before, p_after, places=6)

    def test_inelastic_velocity(self):
        a = Body("A", 2.0, velocity=2.0)
        b = Body("B", 3.0, velocity=0.0)
        v = inelastic_collision_1d(a, b)
        self.assertAlmostEqual(v, (2*2 + 3*0) / (2+3))

if __name__ == "__main__":
    unittest.main()