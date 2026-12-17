# positive-radius

Find certified radii for polynomials with nonnegative rational coefficients.
Pure Python 3.10+, no dependencies. Coefficients are in ascending order.

```python
from fractions import Fraction
from radius import PositivePolynomial

p = PositivePolynomial([1, 0, 1])
assert p.bracket(bits=3) == (Fraction(7,8), Fraction(1))
assert p.peak(Fraction(3,4)) == Fraction(9,16)
```

For the closed complex disk of radius r, the triangle inequality bounds
the maximum relative deviation from the positive constant by the sum
of all nonconstant monomials at r, divided by the constant. Equality
holds at the positive real boundary. This maximum is strictly increasing
unless the polynomial is constant. Horner evaluation and bisection use
exact rationals. The returned interval has width 2^(-bits): its left endpoint
passes the strict test and the right endpoint fails. A constant polynomial
returns None. A target at most one provides a sufficient zero exclusion
radius; the first failed radius need not contain any root.

Use trusted, size-bounded inputs: integer bit lengths and polynomial
degree affect cost. Run `python -m unittest -v` in this directory.
