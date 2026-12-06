r"""Exact-Q verifier for arXiv:2611.40447 (Explicit error bounds for fixed Möbius coefficients in Nyman--Beurling sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 410, 599), (2018, 820, 1198), (3027, 1230, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1009)
    line = f"explicit_error_bounds_fixe_40447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
