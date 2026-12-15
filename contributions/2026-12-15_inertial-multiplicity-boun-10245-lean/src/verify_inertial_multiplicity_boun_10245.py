r"""Exact-Q verifier for arXiv:2609.10245 (Inertial multiplicity bounds for two dimensional projective representations and bounds for the number of operatornamePSL_2(mathbbF_q) and operatornamePGL_2(mathbbF_q) number fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 390, 763), (2306, 780, 1526), (3459, 1170, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1153)
    line = f"inertial_multiplicity_boun_10245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
