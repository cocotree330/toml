'''
Math:
When we add percentages, the percentage of the mixture is the average percentage of all the smaller mixtures.
We start with 30 points of 15%. 30*15 = 405.
Then we have x points of 40%, and the avarage has to be 24%.
(405 + 40x)/(30+x) = 24
405 + 40x = 24(30+x) = 720 + 24x
16x = 315
x = 315/16
If we call the equation above as (a + bx)/(c+x) = d, we can solve for x.
a + bx = dc + dx
x(b-d) = dc - a
x = (dc - a)/(b - d)

also keep it as a tuple so we can see the fraction
'''

# ---- NT.GCD.basic ----
from math import gcd
from fractions import Fraction
from functools import reduce

def gcd_all(*xs):
    """gcd of all the numbers."""
    return reduce(gcd, xs)

def lcm_all(*xs):
    """lcm of all the numbers."""
    return reduce(lambda a, b: a * b // gcd(a, b), xs)

def coprime(a, b):
    """True if gcd(a, b) = 1."""
    return gcd(a, b) == 1

def gcd_frac(*qs):
    """Largest fraction g such that every q / g is an integer."""
    qs = [Fraction(q) for q in qs]
    return Fraction(gcd_all(*[q.numerator for q in qs]), lcm_all(*[q.denominator for q in qs]))

# my code under here

def solve(a, b, c, d):
    first = (d*c - a)
    second = (b-d)
    gcd1 = gcd_all(first, second)
    return (first/gcd1, second/gcd1)

m, n = solve(405, 40, 30, 24)
print(int(m+n))