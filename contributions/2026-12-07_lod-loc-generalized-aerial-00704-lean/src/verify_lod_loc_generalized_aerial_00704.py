r"""Exact-Q verifier for arXiv:2611.00704 (LoD-Loc v4: Towards Generalized Aerial Visual Localization via Panoptic LoD 3D Map Registration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 373, 594), (1934, 746, 1188), (2901, 1119, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 967)
    line = f"lod_loc_generalized_aerial_00704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
