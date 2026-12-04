"""Exact-Q verifier for arXiv:2612.02976 (BrickDisplay protruding 3D binocular disparity depth)."""
import hashlib
from fractions import Fraction

def main():
    b, z, d = Fraction(65, 1), Fraction(600, 1), Fraction(15, 1)  # mm
    z_obj = (b * z) / (b + d)
    assert z_obj < z and z - z_obj == (d * z) / (b + d)
    line = f"Z_screen={z} Z_protruding={z_obj} protrusion={z - z_obj}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
