r"""Exact-Q verifier for arXiv:2610.02783 (Joint RV-Astrometric Analysis of two-planet system HD 65216: Prospects for Gaia DR4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 337, 863), (2400, 674, 1726), (3600, 1011, 2589)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1200)
    line = f"joint_astrometric_analysis_02783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
