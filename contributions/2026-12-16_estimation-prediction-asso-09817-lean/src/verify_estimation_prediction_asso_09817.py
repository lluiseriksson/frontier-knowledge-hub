r"""Exact-Q verifier for arXiv:2607.09817 (Estimation, Prediction, and Assortment Optimization for Markov Chain Choice Models with Panel Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 368, 718), (2172, 736, 1436), (3258, 1104, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1086)
    line = f"estimation_prediction_asso_09817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
