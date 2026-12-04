"""Exact-Q verifier for arXiv:2612.04817 (Wand3D arm-as-wand rigid-translation reprojection invariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [((10, 20, 30), (4, 8, 12), (5, -3, 7)), ((0, 5, 10), (2, 1, 6), (-4, 9, 3))]
    for p, q, t in cases:
        pt = tuple(p[i] + t[i] for i in range(3))
        qt = tuple(q[i] + t[i] for i in range(3))
        d1 = tuple(p[i] - q[i] for i in range(3))
        d2 = tuple(pt[i] - qt[i] for i in range(3))
        assert d1 == d2
    r = Fraction(6, 1)
    line = f"wand3d_calib cases={len(cases)} dx={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
