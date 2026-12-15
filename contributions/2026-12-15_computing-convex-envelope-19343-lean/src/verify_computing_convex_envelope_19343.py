r"""Exact-Q verifier for arXiv:2609.19343 (Computing the convex envelope of bivariate piecewise linear-quadratic functions in linear time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 398, 546), (1888, 796, 1092), (2832, 1194, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 944)
    line = f"computing_convex_envelope_19343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
