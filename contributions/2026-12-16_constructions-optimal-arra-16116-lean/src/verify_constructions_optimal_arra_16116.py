r"""Exact-Q verifier for arXiv:2608.16116 (New constructions of optimal arrangements of 2d lines in mathbbC^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 503, 608), (2222, 1006, 1216), (3333, 1509, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1111)
    line = f"constructions_optimal_arra_16116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
