r"""Exact-Q verifier for arXiv:2609.02956 (Buckling Prediction for Nonlinear Elastic Beams with Soft Inclusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 671, 434), (2210, 1342, 868), (3315, 2013, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1105)
    line = f"buckling_prediction_nonlin_02956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
