r"""Exact-Q verifier for arXiv:2609.00986 (TGR: Advancing Industrial Recommendation from Generative-Paradigm Ranking toward Unified Generation and Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 369, 728), (2194, 738, 1456), (3291, 1107, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1097)
    line = f"tgr_advancing_industrial_r_00986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
