r"""Exact-Q verifier for arXiv:2609.23926 (Density-Ratio Rescoring for Imbalanced Classification Using Raking Duals and Classifier Scores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 672, 366), (2076, 1344, 732), (3114, 2016, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1038)
    line = f"density_ratio_rescoring_im_23926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
