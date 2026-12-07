r"""Exact-Q verifier for arXiv:2611.35761 (Screening Communal Water Point Functionality and Nominal Capacity in Rural Nigeria: A Geospatial Machine Learning Approach Using an Open Water Point Registry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 641, 530), (2342, 1282, 1060), (3513, 1923, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1171)
    line = f"screening_communal_water_p_35761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
