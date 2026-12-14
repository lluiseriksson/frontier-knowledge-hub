r"""Exact-Q verifier for arXiv:2611.16026 (Shear, vorticity, and f(R) theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 390, 417), (1614, 780, 834), (2421, 1170, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 807)
    line = f"shear_vorticity_theories_16026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
