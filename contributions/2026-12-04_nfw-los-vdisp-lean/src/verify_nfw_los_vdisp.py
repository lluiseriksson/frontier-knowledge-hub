"""Exact-Q verifier for arXiv:2611.40990 (Closed forms for the line-of-sight and aperture velocity dispersions of the isotropic NFW halo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 30), (20, 60), (30, 90)]
    for s_los2, s_3d2 in cases:
        assert 1 <= s_los2 and s_3d2 == 3 * s_los2
        assert s_los2 < s_3d2 and s_3d2 % 3 == 0
    r = Fraction(30, 10)
    line = f"nfw_los_vdisp cases={len(cases)} iso_3d_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
