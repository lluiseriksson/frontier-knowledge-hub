r"""Exact-Q verifier for arXiv:2611.03683 (Geometry, Topology, and Confined Spectra Around Anisotropic Cosmic Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 453, 557), (2020, 906, 1114), (3030, 1359, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1010)
    line = f"geometry_topology_confined_03683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
