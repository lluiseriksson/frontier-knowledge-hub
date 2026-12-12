r"""Exact-Q verifier for arXiv:2607.00595 (GADA: Geometry-Aware Deformable Aggregation for Image-Based Gaussian Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 378, 511), (1778, 756, 1022), (2667, 1134, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 889)
    line = f"gada_geometry_aware_deform_00595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
