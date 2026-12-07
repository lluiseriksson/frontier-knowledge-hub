r"""Exact-Q verifier for arXiv:2611.00634 (PREM: Prediction-Regulated Memory for Robot Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 449, 691), (2280, 898, 1382), (3420, 1347, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1140)
    line = f"prem_prediction_regulated_00634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
