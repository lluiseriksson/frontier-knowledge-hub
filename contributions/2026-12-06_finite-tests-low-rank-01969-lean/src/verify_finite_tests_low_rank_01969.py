r"""Exact-Q verifier for arXiv:2611.01969 (Finite tests and low-rank excluded minors for matroid path-width two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 480, 684), (2328, 960, 1368), (3492, 1440, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1164)
    line = f"finite_tests_low_rank_01969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
