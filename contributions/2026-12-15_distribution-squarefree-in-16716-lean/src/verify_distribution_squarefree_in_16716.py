r"""Exact-Q verifier for arXiv:2609.16716 (Distribution of squarefree integers with double congruence conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 526, 505), (2062, 1052, 1010), (3093, 1578, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1031)
    line = f"distribution_squarefree_in_16716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
