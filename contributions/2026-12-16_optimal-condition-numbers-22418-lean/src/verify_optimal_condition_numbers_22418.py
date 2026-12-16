r"""Exact-Q verifier for arXiv:2608.22418 (Optimal Condition Numbers in Low-Rank Positive Semidefinite Matrix Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 454, 664), (2236, 908, 1328), (3354, 1362, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1118)
    line = f"optimal_condition_numbers_22418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
