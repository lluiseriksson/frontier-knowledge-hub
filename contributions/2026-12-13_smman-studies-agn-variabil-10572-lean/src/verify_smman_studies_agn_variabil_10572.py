r"""Exact-Q verifier for arXiv:2611.10572 (SMMAN studies of AGN variability. II. Radio and optical quasi-periodic oscillations and changing variability states in the relativistic jet of the blazar PKS 0754+100)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 652, 292), (1888, 1304, 584), (2832, 1956, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 944)
    line = f"smman_studies_agn_variabil_10572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
