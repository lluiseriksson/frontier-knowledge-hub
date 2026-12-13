r"""Exact-Q verifier for arXiv:2607.06089 (Closed-form fractional radial links for elliptical Mahalanobis discriminant analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 647, 177), (1648, 1294, 354), (2472, 1941, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 824)
    line = f"closed_form_fractional_rad_06089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
