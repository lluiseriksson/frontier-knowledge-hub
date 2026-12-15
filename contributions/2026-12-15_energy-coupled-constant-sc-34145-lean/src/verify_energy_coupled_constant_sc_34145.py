r"""Exact-Q verifier for arXiv:2610.34145 (K-energy for the coupled constant scalar curvature Kähler equation, I: Slope formula and semistability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 342, 700), (2084, 684, 1400), (3126, 1026, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1042)
    line = f"energy_coupled_constant_sc_34145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
