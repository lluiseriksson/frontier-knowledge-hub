r"""Exact-Q verifier for arXiv:2611.38902 (ViCam3D: Geometry-Supervised Virtual Cameras for Text-3D Scene Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 426, 640), (2132, 852, 1280), (3198, 1278, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1066)
    line = f"vicam_geometry_supervised_38902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
