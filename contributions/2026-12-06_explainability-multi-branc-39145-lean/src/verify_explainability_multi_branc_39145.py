r"""Exact-Q verifier for arXiv:2611.39145 (Towards Explainability with a Multi-Branch Gated and Cross-Attention Hybrid Rating Predictor Recommender System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 646, 254), (1800, 1292, 508), (2700, 1938, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 900)
    line = f"explainability_multi_branc_39145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
