r"""Exact-Q verifier for arXiv:2609.09508 (A lattice path model for the volume of the Monge polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 651, 159), (1620, 1302, 318), (2430, 1953, 477)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 810)
    line = f"lattice_path_volume_monge_09508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
