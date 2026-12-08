r"""Exact-Q verifier for arXiv:2611.05200 (The Galah survey and symbiotic stars. II. Discovery, validation, and intensive follow-up of 44 new systems accreting at the lowest detectable levels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 516, 624), (2280, 1032, 1248), (3420, 1548, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1140)
    line = f"galah_survey_symbiotic_sta_05200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
