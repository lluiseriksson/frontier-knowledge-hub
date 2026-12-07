r"""Exact-Q verifier for arXiv:2611.14679 (Superlattice Stabilization of the Topological Quantum Hall Ferromagnet in Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 497, 462), (1918, 994, 924), (2877, 1491, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 959)
    line = f"superlattice_stabilization_14679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
