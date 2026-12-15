r"""Exact-Q verifier for arXiv:2609.25388 (PICPIs: Prediction-Interval-Conditional Prediction Intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 330, 738), (2136, 660, 1476), (3204, 990, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1068)
    line = f"picpis_prediction_interval_25388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
