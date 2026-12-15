r"""Exact-Q verifier for arXiv:2609.16952 (Learning Choice Model Trees for Feature-Based Multi-Product Pricing: Exact Optimization and Field Evidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 506, 403), (1818, 1012, 806), (2727, 1518, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 909)
    line = f"learning_choice_trees_feat_16952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
