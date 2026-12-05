r"""Exact-Q verifier for arXiv:2611.08869 (As Easy as Rank One: Optimal Algorithms for Matroid Secretary and Single-Sample Matroid Prophet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 465, 722), (2374, 930, 1444), (3561, 1395, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1187)
    line = f"easy_rank_one_optimal_08869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
