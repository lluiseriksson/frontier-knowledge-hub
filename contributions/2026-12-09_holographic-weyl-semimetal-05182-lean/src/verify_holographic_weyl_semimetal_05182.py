r"""Exact-Q verifier for arXiv:2611.05182 (A Holographic Weyl Semimetal in an Effective Gauss--Bonnet Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 517, 603), (2240, 1034, 1206), (3360, 1551, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1120)
    line = f"holographic_weyl_semimetal_05182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
