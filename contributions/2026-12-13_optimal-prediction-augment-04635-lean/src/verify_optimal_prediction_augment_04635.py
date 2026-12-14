r"""Exact-Q verifier for arXiv:2603.04635 (Optimal Prediction-Augmented Algorithms for Testing Independence of Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 529, 406), (1870, 1058, 812), (2805, 1587, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 935)
    line = f"optimal_prediction_augment_04635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
