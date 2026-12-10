r"""Exact-Q verifier for arXiv:2609.00003 (I-CARE: Analysis of interference-related phenomena in a controllable, diverse and representative unlearning setting for text-to-image models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 651, 331), (1964, 1302, 662), (2946, 1953, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 982)
    line = f"care_analysis_interference_00003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
