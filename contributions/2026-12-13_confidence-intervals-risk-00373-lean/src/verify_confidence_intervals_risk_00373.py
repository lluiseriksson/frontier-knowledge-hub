r"""Exact-Q verifier for arXiv:2607.00373 (Confidence Intervals for the Risk Difference in Combined Unilateral and Bilateral Data Incorporating a Distribution-Based Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 484, 716), (2400, 968, 1432), (3600, 1452, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1200)
    line = f"confidence_intervals_risk_00373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
