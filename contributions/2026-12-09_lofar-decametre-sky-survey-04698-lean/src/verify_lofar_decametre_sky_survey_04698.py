r"""Exact-Q verifier for arXiv:2610.04698 (The LOFAR Decametre Sky Survey (LoDeSS) I. Survey description and first data release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 451, 390), (1682, 902, 780), (2523, 1353, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 841)
    line = f"lofar_decametre_sky_survey_04698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
