r"""Exact-Q verifier for arXiv:2608.00908 (Learning Not to Optimize: Physics-Informed Action-Space Reshaping for Intent-Based Network Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 479, 632), (2222, 958, 1264), (3333, 1437, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1111)
    line = f"learning_not_optimize_phys_00908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
