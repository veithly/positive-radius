"""Exact radius certificates for nonnegative rational polynomials."""

from fractions import Fraction
from numbers import Rational


def _rational(a):
    if not isinstance(a, Rational) or isinstance(a, bool):
        raise TypeError("use integers or fractions; floats are not exact inputs")
    return Fraction(a)


class PositivePolynomial:
    """Polynomial with ascending coefficients and positive constant term."""

    def __init__(self, coeffs):
        values = tuple(map(_rational, coeffs))
        if not values or values[0] <= 0 or any(x < 0 for x in values):
            raise ValueError("expected positive constant and nonnegative tail")
        self._tail = tuple(x / values[0] for x in values[1:])

    def peak(self, radius):
        """Maximum of |P(z)-P(0)|/P(0) on the closed complex disk."""
        r = _rational(radius)
        if r < 0:
            raise ValueError("radius must be nonnegative")
        v = Fraction(0)
        for c in reversed(self._tail):
            v = r * (v + c)
        return v

    def bracket(self, target=1, bits=32):
        """Return safe, unsafe dyadic radii one grid unit apart, or None.

        The safe endpoint has peak strictly less than target. For a
        constant polynomial, all nonnegative radii are safe.
        """
        t = _rational(target)
        if t <= 0:
            raise ValueError("target must be positive")
        if type(bits) is not int or bits < 0:
            raise ValueError("bits must be a nonnegative integer")
        if not any(self._tail):
            return None
        scale = 1 << bits
        low, high = 0, scale
        while self.peak(Fraction(high, scale)) < t:
            low, high = high, 2 * high
        while high - low > 1:
            mid = (low + high) // 2
            if self.peak(Fraction(mid, scale)) < t:
                low = mid
            else:
                high = mid
        return Fraction(low, scale), Fraction(high, scale)
