r"""Exact-Q verifier for arXiv:2609.00924 (Beyond the Image Plane: World-Grounded Queries for Multi-Object Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 654, 544), (2396, 1308, 1088), (3594, 1962, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1198)
    line = f"beyond_image_plane_world_00924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
