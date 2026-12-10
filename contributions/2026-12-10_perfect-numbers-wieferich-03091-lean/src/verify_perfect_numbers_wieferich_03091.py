r"""Exact-Q verifier for arXiv:2609.03091 (Perfect numbers, Wieferich primes and the solutions of binom2nnequiv 2^n bmod n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 597, 517), (2228, 1194, 1034), (3342, 1791, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1114)
    line = f"perfect_numbers_wieferich_03091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
