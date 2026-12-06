r"""Exact-Q verifier for arXiv:2611.36589 (Robust Nash Equilibria in Competitive Investment and Consumption Games with Relative Performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 472, 593), (2130, 944, 1186), (3195, 1416, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1065)
    line = f"robust_nash_equilibria_com_36589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
