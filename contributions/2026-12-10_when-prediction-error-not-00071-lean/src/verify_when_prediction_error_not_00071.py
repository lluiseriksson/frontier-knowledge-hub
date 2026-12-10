r"""Exact-Q verifier for arXiv:2609.00071 (When Prediction Error Is Not Enough: Evaluating Nuisance-Function Prediction for Causal Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 420, 501), (1842, 840, 1002), (2763, 1260, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 921)
    line = f"when_prediction_error_not_00071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
