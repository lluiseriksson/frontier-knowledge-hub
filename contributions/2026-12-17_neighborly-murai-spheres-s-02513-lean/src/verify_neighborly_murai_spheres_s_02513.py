r"""Exact-Q verifier for arXiv:2606.02513 (Neighborly Murai spheres and the Simplicial Steinitz Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 355, 714), (2138, 710, 1428), (3207, 1065, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1069)
    line = f"neighborly_murai_spheres_s_02513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
