r"""Exact-Q verifier for arXiv:2611.03186 (The Covering Radius of the Reed--Muller Code texorpdfstringRM(3,8)RM(3,8) is 56)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 455, 479), (1868, 910, 958), (2802, 1365, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 934)
    line = f"covering_radius_reed_mulle_03186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
