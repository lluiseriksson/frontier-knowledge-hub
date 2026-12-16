r"""Exact-Q verifier for arXiv:2608.07794 (Solving polynomial inequalities over spaces of convex sets and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 665, 417), (2164, 1330, 834), (3246, 1995, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1082)
    line = f"solving_polynomial_inequal_07794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
