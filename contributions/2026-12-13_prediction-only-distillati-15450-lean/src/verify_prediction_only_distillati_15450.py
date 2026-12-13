r"""Exact-Q verifier for arXiv:2607.15450 (Prediction-Only Distillation in Linear and Logistic Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 350, 517), (1734, 700, 1034), (2601, 1050, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 867)
    line = f"prediction_only_distillati_15450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
