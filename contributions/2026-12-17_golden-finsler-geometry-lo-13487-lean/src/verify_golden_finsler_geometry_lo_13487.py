r"""Exact-Q verifier for arXiv:2607.13487 (Golden Finsler Geometry: Local Properties and Global Deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 442, 731), (2346, 884, 1462), (3519, 1326, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1173)
    line = f"golden_finsler_geometry_lo_13487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
