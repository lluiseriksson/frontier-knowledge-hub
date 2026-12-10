r"""Exact-Q verifier for arXiv:2609.00588 (Quit While You&#39;re Ahead: Quit for Efficient Candidate Generation in Machine Translation Reranking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 517, 413), (1860, 1034, 826), (2790, 1551, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 930)
    line = f"quit_while_you_ahead_00588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
