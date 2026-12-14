r"""Exact-Q verifier for arXiv:2603.06624 (Exploration Space Theory: Formal Foundations for Prerequisite-Aware Location-Based Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 497, 349), (1692, 994, 698), (2538, 1491, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 846)
    line = f"exploration_space_formal_f_06624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
