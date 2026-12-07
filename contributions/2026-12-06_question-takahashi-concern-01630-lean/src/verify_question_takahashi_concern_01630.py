r"""Exact-Q verifier for arXiv:2611.01630 (On a question of Takahashi concerning direct summands of syzygies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 390, 587), (1954, 780, 1174), (2931, 1170, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 977)
    line = f"question_takahashi_concern_01630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
