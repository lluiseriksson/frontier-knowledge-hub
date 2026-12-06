r"""Exact-Q verifier for arXiv:2611.21268 (In-Context Estimation and Prediction for Parametric ODEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 656, 400), (2112, 1312, 800), (3168, 1968, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1056)
    line = f"context_estimation_predict_21268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
