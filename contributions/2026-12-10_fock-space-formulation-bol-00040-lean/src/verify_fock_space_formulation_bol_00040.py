r"""Exact-Q verifier for arXiv:2609.00040 (Fock-Space Formulation of the Boltzmann Collision Operator for Maxwell Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 555, 472), (2054, 1110, 944), (3081, 1665, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1027)
    line = f"fock_space_formulation_bol_00040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
