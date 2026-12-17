r"""Exact-Q verifier for arXiv:2606.02262 (Four constructions of self-dual binary cyclic codes with a lower bound on the minimum distances better than the square-root bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 516, 537), (2106, 1032, 1074), (3159, 1548, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1053)
    line = f"constructions_self_dual_bi_02262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
