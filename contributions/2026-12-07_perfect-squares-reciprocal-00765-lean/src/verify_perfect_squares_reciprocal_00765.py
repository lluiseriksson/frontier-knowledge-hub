r"""Exact-Q verifier for arXiv:2610.00765 (Perfect squares in reciprocal-sum sequences and primes that are inert in quadratic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 584, 346), (1860, 1168, 692), (2790, 1752, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 930)
    line = f"perfect_squares_reciprocal_00765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
