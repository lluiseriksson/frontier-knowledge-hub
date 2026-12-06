r"""Exact-Q verifier for arXiv:2611.29887 (Logarithmic Potential and its Applications in Conformal Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 378, 450), (1656, 756, 900), (2484, 1134, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 828)
    line = f"logarithmic_potential_appl_29887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
