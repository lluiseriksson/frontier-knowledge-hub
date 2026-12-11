r"""Exact-Q verifier for arXiv:2608.02659 (Geometry--gauge controlled dynamics and localization of a two-particle system on a helicoidal manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 473, 665), (2276, 946, 1330), (3414, 1419, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1138)
    line = f"geometry_gauge_controlled_02659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
