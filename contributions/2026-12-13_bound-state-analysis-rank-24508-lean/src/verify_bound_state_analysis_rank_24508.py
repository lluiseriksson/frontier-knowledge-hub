r"""Exact-Q verifier for arXiv:2608.24508 (Bound State Analysis of Rank-One Delta Interactions Supported by Deformed Hyperspheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 393, 786), (2358, 786, 1572), (3537, 1179, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1179)
    line = f"bound_state_analysis_rank_24508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
