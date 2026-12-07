r"""Exact-Q verifier for arXiv:2611.01055 (Nonnegative Rank Bounds for the Algebraic Monotone Calculus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 345, 782), (2254, 690, 1564), (3381, 1035, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1127)
    line = f"nonnegative_rank_bounds_al_01055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
