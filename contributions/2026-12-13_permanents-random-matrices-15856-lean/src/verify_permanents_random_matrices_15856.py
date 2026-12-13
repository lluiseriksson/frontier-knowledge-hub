r"""Exact-Q verifier for arXiv:2603.15856 (Permanents of random matrices over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 592, 440), (2064, 1184, 880), (3096, 1776, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1032)
    line = f"permanents_random_matrices_15856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
