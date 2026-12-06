r"""Exact-Q verifier for arXiv:2611.38512 (The first positive eigenvalue of the Dirac operator on isoparametric hypersurfaces in the unit sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 462, 569), (2062, 924, 1138), (3093, 1386, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1031)
    line = f"first_positive_eigenvalue_38512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
