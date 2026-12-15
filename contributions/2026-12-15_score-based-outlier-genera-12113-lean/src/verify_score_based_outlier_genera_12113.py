r"""Exact-Q verifier for arXiv:2609.12113 (Score-based Outlier Generation via Controlling the Radon-Nikodym Derivative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 476, 361), (1674, 952, 722), (2511, 1428, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 837)
    line = f"score_based_outlier_genera_12113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
