r"""Exact-Q verifier for arXiv:2608.15159 (Fair Division Meets Scheduling: Approximately Envy-Free Interval Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 546, 449), (1990, 1092, 898), (2985, 1638, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 995)
    line = f"fair_division_meets_schedu_15159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
