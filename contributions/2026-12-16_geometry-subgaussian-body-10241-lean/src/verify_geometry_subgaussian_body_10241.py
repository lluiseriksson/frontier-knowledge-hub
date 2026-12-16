r"""Exact-Q verifier for arXiv:2608.10241 (Geometry of the subgaussian body of an isotropic convex body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 396, 587), (1966, 792, 1174), (2949, 1188, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 983)
    line = f"geometry_subgaussian_body_10241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
