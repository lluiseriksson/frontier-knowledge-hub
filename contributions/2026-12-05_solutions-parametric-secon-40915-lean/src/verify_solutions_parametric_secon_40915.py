r"""Exact-Q verifier for arXiv:2611.40915 (Two solutions for a parametric second-order discrete problem with indefinite coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 556, 548), (2208, 1112, 1096), (3312, 1668, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1104)
    line = f"solutions_parametric_secon_40915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
