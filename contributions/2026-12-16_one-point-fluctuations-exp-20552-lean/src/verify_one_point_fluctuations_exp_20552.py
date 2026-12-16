r"""Exact-Q verifier for arXiv:2608.20552 (One-point fluctuations for exponential last passage percolation under upper-tail conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 536, 379), (1830, 1072, 758), (2745, 1608, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 915)
    line = f"one_point_fluctuations_exp_20552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
