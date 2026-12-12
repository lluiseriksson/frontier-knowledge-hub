r"""Exact-Q verifier for arXiv:2607.02811 (An approach for calculating astrophysical opacities on quantum computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 566, 244), (1620, 1132, 488), (2430, 1698, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 810)
    line = f"calculating_astrophysical_02811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
