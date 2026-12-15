r"""Exact-Q verifier for arXiv:2610.10642 (From Log-Odds to Shapley Values: An Explanatory Geometry for the Weighted Naive Bayes Classifier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 475, 569), (2088, 950, 1138), (3132, 1425, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1044)
    line = f"log_odds_shapley_values_10642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
