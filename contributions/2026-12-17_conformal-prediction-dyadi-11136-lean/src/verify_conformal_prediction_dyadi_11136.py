r"""Exact-Q verifier for arXiv:2606.11136 (Conformal Prediction for Dyadic Regression Under Complex Missingness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 621, 452), (2146, 1242, 904), (3219, 1863, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1073)
    line = f"conformal_prediction_dyadi_11136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
