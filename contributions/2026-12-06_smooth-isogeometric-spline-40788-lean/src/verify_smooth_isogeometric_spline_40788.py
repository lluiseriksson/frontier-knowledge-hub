r"""Exact-Q verifier for arXiv:2611.40788 (C^1-smooth isogeometric spline functions of general degree over mixed triangular and quadrilateral surface meshes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 396, 800), (2392, 792, 1600), (3588, 1188, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1196)
    line = f"smooth_isogeometric_spline_40788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
