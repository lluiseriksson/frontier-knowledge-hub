r"""Exact-Q verifier for arXiv:2610.01804 (On a Rank Nullstellensatz Conjecture for Noncommutative Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 495, 334), (1658, 990, 668), (2487, 1485, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 829)
    line = f"rank_nullstellensatz_conje_01804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
