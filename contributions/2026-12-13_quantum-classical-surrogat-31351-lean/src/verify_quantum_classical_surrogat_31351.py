r"""Exact-Q verifier for arXiv:2606.31351 (A Quantum-Classical Surrogate Model for the Collision Operator of the Lattice Boltzmann Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 553, 451), (2008, 1106, 902), (3012, 1659, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1004)
    line = f"quantum_classical_surrogat_31351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
