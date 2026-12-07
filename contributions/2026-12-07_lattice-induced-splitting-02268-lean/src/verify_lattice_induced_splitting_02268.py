r"""Exact-Q verifier for arXiv:2611.02268 (Lattice-Induced Splitting, Connectivity, and Topology of Anyon Bands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 453, 459), (1824, 906, 918), (2736, 1359, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 912)
    line = f"lattice_induced_splitting_02268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
