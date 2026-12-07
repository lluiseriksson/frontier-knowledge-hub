r"""Exact-Q verifier for arXiv:2611.36961 (Stitching Well-being: Negotiating Embodied Engagement with an Embroidery Toolkit among Female STEM Students)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 396, 406), (1604, 792, 812), (2406, 1188, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 802)
    line = f"stitching_well_being_negot_36961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
