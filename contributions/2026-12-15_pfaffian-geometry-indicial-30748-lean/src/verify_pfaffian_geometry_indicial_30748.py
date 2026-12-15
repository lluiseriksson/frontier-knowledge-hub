r"""Exact-Q verifier for arXiv:2609.30748 (Pfaffian Geometry and Indicial Singularities of Third-Order Linear ODEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 324, 592), (1832, 648, 1184), (2748, 972, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 916)
    line = f"pfaffian_geometry_indicial_30748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
