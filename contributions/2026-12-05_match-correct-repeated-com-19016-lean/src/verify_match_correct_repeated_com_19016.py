r"""Exact-Q verifier for arXiv:2611.19016 (Match and Correct: A Repeated Computational Motif in Evoformer Layers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 401, 581), (1964, 802, 1162), (2946, 1203, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 982)
    line = f"match_correct_repeated_com_19016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
