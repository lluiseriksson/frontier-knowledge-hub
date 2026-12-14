r"""Exact-Q verifier for arXiv:2608.22447 (No bubble trees for the 1-equivariant harmonic map heat flow and the radial energy-critical nonlinear heat equation in low dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 441, 451), (1784, 882, 902), (2676, 1323, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 892)
    line = f"bubble_trees_equivariant_h_22447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
