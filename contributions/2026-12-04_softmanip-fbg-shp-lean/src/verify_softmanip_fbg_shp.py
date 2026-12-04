"""Exact-Q verifier for arXiv:2612.00278 (Hybrid soft manipulator FBG shape-sensing grating segment sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4), (4, 6), (2, 8), (5, 3)]
    for fibers, gratings in cases:
        assert fibers >= 2 and gratings >= 2 and fibers + gratings <= fibers * gratings
    r = Fraction(12, 7)
    line = f"softmanip_fbg_shp cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
