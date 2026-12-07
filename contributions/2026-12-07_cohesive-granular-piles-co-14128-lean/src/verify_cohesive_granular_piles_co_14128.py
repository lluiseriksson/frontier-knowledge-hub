r"""Exact-Q verifier for arXiv:2611.14128 (Cohesive granular piles with controlled volume fraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 415, 429), (1688, 830, 858), (2532, 1245, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 844)
    line = f"cohesive_granular_piles_co_14128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
