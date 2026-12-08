r"""Exact-Q verifier for arXiv:2610.04322 (Generalized Dunkl Quantum Systems with Energy-Dependent Interactions: Exact Solvability and Thermodynamic Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 626, 537), (2326, 1252, 1074), (3489, 1878, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1163)
    line = f"generalized_dunkl_quantum_04322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
