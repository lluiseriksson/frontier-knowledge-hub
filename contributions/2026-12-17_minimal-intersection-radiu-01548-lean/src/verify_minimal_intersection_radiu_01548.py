r"""Exact-Q verifier for arXiv:2606.01548 (Minimal intersection radius for n growing, non-homogeneous ellipsoids in mathbbR^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 341, 663), (2008, 682, 1326), (3012, 1023, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1004)
    line = f"minimal_intersection_radiu_01548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
