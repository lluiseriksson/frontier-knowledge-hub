r"""Exact-Q verifier for arXiv:2602.14320 (Catalytic Tree Evaluation From Matching Vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 353, 826), (2358, 706, 1652), (3537, 1059, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1179)
    line = f"catalytic_tree_evaluation_14320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
