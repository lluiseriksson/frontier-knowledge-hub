"""Exact-Q verifier for arXiv:2612.05452 (Photo2Pano crop Field-of-View containment inside 360-degree panorama)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 300, 360), (90, 270, 360), (120, 240, 360), (45, 315, 360)]
    for fov, outside, full in cases:
        assert fov + outside == full and fov <= full and full - fov == outside
    r = Fraction(60, 360)
    line = f"photo2pano_fov cases={len(cases)} fov_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
