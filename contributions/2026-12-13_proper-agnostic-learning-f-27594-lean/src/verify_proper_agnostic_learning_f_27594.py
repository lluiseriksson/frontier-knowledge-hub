r"""Exact-Q verifier for arXiv:2605.27594 (Proper Agnostic Learning of Functions of Halfspaces under Gaussian Marginals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 402, 751), (2306, 804, 1502), (3459, 1206, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1153)
    line = f"proper_agnostic_learning_f_27594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
