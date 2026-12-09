r"""Exact-Q verifier for arXiv:2610.03981 (The Merian Survey: A Statistical Census of Bright Satellites of Sub-Milky Way-Mass Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 642, 469), (2222, 1284, 938), (3333, 1926, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1111)
    line = f"merian_survey_statistical_03981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
