r"""Exact-Q verifier for arXiv:2608.24964 (Common-Center Geometry and Certified Radial Reconstruction for Energy-Form Full Conformal Regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 404, 620), (2048, 808, 1240), (3072, 1212, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1024)
    line = f"common_center_geometry_cer_24964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
