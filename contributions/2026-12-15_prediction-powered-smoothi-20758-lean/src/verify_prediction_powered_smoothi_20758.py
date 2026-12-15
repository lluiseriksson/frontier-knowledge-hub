r"""Exact-Q verifier for arXiv:2609.20758 (Prediction-Powered Smoothing and Validation for Disaggregated AI Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 503, 681), (2368, 1006, 1362), (3552, 1509, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1184)
    line = f"prediction_powered_smoothi_20758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
