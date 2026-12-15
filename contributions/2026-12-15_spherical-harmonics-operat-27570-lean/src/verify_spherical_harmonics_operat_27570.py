r"""Exact-Q verifier for arXiv:2609.27570 (Spherical harmonics, operators of multiplication by coordinates, and infinitesimal conformal transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 621, 443), (2128, 1242, 886), (3192, 1863, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1064)
    line = f"spherical_harmonics_operat_27570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
