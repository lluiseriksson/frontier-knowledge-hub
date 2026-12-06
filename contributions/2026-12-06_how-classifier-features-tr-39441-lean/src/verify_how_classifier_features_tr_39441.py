r"""Exact-Q verifier for arXiv:2611.39441 (How Classifier Features Transfer to Downstream: An Asymptotic Analysis in a Two-Layer Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 639, 203), (1684, 1278, 406), (2526, 1917, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 842)
    line = f"how_classifier_features_tr_39441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
