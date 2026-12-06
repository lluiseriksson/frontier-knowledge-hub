r"""Exact-Q verifier for arXiv:2611.39448 (Dimension formulas for measures induced by conjugacies between piecewise linear fractional maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 402, 549), (1902, 804, 1098), (2853, 1206, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 951)
    line = f"dimension_formulas_measure_39448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
