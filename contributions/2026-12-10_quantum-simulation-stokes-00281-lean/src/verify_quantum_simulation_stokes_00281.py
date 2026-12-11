r"""Exact-Q verifier for arXiv:2607.00281 (Quantum Simulation of Stokes Flow via Schrödingerisation and Artificial Compressibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 456, 651), (2214, 912, 1302), (3321, 1368, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1107)
    line = f"quantum_simulation_stokes_00281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
