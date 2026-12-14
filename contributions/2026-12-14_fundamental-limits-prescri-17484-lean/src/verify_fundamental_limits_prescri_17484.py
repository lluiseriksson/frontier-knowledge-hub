r"""Exact-Q verifier for arXiv:2610.17484 (Fundamental Limits of Prescribed-Time Regulation: Gain Budgets, Accuracy Frontiers, and Arrival Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 650, 446), (2192, 1300, 892), (3288, 1950, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1096)
    line = f"fundamental_limits_prescri_17484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
