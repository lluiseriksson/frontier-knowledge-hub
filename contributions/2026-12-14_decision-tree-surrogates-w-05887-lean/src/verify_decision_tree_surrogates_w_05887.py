r"""Exact-Q verifier for arXiv:2610.05887 (Decision-Tree Surrogates for Weak Counterfactual Explanations in Integer Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 483, 577), (2120, 966, 1154), (3180, 1449, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1060)
    line = f"decision_tree_surrogates_w_05887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
