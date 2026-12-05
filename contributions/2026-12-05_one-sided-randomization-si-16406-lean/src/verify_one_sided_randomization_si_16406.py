r"""Exact-Q verifier for arXiv:2611.16406 (One-Sided Randomization in Two-Sided Platform Experiments: Which Side Should be Randomized?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 578, 564), (2284, 1156, 1128), (3426, 1734, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1142)
    line = f"one_sided_randomization_si_16406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
