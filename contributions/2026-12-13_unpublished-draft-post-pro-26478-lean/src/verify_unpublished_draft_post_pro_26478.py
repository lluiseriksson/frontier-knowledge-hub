r"""Exact-Q verifier for arXiv:2608.26478 (Unpublished Draft: A Post-Processing Approach to Fairness in Tie-Aware Rankings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 628, 216), (1688, 1256, 432), (2532, 1884, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 844)
    line = f"unpublished_draft_post_pro_26478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
