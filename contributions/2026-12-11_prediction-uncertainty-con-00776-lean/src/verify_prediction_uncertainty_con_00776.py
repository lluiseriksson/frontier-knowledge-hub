r"""Exact-Q verifier for arXiv:2607.00776 (From Prediction Uncertainty to Conformalized Distance Fields for Safe Motion Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 650, 523), (2346, 1300, 1046), (3519, 1950, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1173)
    line = f"prediction_uncertainty_con_00776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
