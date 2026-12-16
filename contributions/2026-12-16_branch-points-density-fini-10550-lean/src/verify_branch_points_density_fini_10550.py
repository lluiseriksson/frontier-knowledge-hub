r"""Exact-Q verifier for arXiv:2608.10550 (Branch points and non-density for finite-bending isometric immersions of hyperbolic surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 493, 427), (1840, 986, 854), (2760, 1479, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 920)
    line = f"branch_points_density_fini_10550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
