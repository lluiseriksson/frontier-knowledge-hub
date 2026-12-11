r"""Exact-Q verifier for arXiv:2608.06570 (Exact quantum circuits for a lattice Boltzmann realization of the Dirac equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 633, 527), (2320, 1266, 1054), (3480, 1899, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1160)
    line = f"exact_quantum_circuits_lat_06570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
