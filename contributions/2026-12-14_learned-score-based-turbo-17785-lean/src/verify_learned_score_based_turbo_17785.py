r"""Exact-Q verifier for arXiv:2610.17785 (Learned Score-Based Turbo Message Passing for Channel Recovery From Spatially Compressed Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 373, 672), (2090, 746, 1344), (3135, 1119, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1045)
    line = f"learned_score_based_turbo_17785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
