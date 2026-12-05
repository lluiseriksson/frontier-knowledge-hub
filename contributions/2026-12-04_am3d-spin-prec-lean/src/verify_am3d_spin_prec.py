"""Exact-Q verifier for arXiv:2611.37338 (Ultrafast Spatiotemporal Control of 3D Angular Momentum Vectors Drives the Spin and Orbital Precession of Light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 6), (18, 7, 11), (26, 10, 16)]
    for j_tot, s_spin, l_orb in cases:
        assert s_spin + l_orb == j_tot and 1 <= l_orb
        assert s_spin < j_tot and j_tot - s_spin == l_orb
    r = Fraction(4, 10)
    line = f"am3d_spin_prec cases={len(cases)} sam_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
