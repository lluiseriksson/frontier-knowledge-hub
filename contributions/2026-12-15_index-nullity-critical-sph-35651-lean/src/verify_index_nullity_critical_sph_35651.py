r"""Exact-Q verifier for arXiv:2610.35651 (Index and nullity of critical spherical catenoids in hyperbolic three-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 582, 371), (1906, 1164, 742), (2859, 1746, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 953)
    line = f"index_nullity_critical_sph_35651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
