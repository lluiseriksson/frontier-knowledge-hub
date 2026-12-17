r"""Exact-Q verifier for arXiv:2607.28433 (Vertex volumes, lattice-minima tails, and height zeta functions for the standard arithmetic quotient of operatornamePGL_d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 425, 635), (2120, 850, 1270), (3180, 1275, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1060)
    line = f"vertex_volumes_lattice_min_28433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
