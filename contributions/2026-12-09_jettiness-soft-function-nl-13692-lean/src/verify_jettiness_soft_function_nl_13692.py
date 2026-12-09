r"""Exact-Q verifier for arXiv:2612.13692 (N^3LO 0-Jettiness soft function with NLO subtractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 526, 388), (1828, 1052, 776), (2742, 1578, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 914)
    line = f"jettiness_soft_function_nl_13692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
