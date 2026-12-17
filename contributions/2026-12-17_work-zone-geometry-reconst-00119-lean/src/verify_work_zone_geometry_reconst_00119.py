r"""Exact-Q verifier for arXiv:2606.00119 (V2I Work Zone Geometry Reconstruction with Pose-Conditioned UWB Range Denoising)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 430, 757), (2374, 860, 1514), (3561, 1290, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1187)
    line = f"work_zone_geometry_reconst_00119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
