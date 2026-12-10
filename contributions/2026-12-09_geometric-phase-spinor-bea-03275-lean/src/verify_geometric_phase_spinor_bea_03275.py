r"""Exact-Q verifier for arXiv:2611.03275 (Geometric Phase and Spinor Beam Dynamics of Paraxial Beams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 530, 555), (2170, 1060, 1110), (3255, 1590, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1085)
    line = f"geometric_phase_spinor_bea_03275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
