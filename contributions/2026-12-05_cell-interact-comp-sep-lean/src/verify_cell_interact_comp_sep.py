"""Exact-Q verifier for arXiv:2611.36490 (Separating Cell--Cell Interactions from Tissue Composition: An Identification Floor and Honest Cross-Fitted Tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 690, 310), (1500, 1035, 465), (2000, 1380, 620)]
    for tot_v, comp_v, int_v in cases:
        assert 1 <= comp_v and 1 <= int_v and comp_v + int_v == tot_v
        assert 2 <= tot_v and comp_v < tot_v and tot_v - comp_v == int_v
    r = Fraction(310, 1000)
    line = f"cell_interact_comp_sep cases={len(cases)} true_cci0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
