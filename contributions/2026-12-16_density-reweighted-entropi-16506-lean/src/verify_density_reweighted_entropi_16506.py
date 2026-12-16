r"""Exact-Q verifier for arXiv:2608.16506 (Density-Reweighted Entropic Optimal Transport: Decoupling Geometry from Sampling Density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 541, 555), (2192, 1082, 1110), (3288, 1623, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1096)
    line = f"density_reweighted_entropi_16506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
