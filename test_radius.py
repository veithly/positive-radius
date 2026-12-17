import random
import unittest
from fractions import Fraction as Q
from radius import PositivePolynomial as P


class TestRadius(unittest.TestCase):
    def test_unit_edge(self):
        self.assertEqual(P([1,0,1]).bracket(bits=3), (Q(7,8),Q(1)))
        self.assertEqual(P([2,1]).bracket(bits=0), (Q(1),Q(2)))

    def test_unbounded(self):
        self.assertIsNone(P([10,0,0]).bracket())
        self.assertEqual(P([9]).peak(2**500),0)

    def test_scale(self):
        self.assertEqual(P([3,9,5]).bracket(), P([Q(3,2),Q(9,2),Q(5,2)]).bracket())

    def test_far(self):
        self.assertEqual(P([2**500,1]).bracket(bits=1)[1], 2**500)

    def test_invalid(self):
        for coeffs in ([],[0],[1,-1]):
            with self.assertRaises(ValueError): P(coeffs)
        with self.assertRaises(TypeError): P([1.0])
        with self.assertRaises(ValueError): P([1]).peak(-1)
        with self.assertRaises(ValueError): P([1]).bracket(0)
        with self.assertRaises(ValueError): P([1]).bracket(bits=True)

    def test_direct(self):
        rng = random.Random(287)
        for _ in range(512):
            cs = [rng.randrange(1,31)] + [rng.randrange(7) for _ in range(8)] + [1]
            t = Q(rng.randrange(1,80),rng.randrange(1,7))
            k = rng.randrange(16)
            lo,hi = P(cs).bracket(t,k)
            def direct(x):
                return sum(a*x**i for i,a in enumerate(cs[1:],1))/cs[0]
            self.assertLess(direct(lo),t)
            self.assertGreaterEqual(direct(hi),t)
            self.assertEqual(hi-lo,Q(1,2**k))


if __name__=='__main__':
    unittest.main()
