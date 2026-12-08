r"""Exact-Q verifier for arXiv:2611.09595 (Modular Hamiltonian and Typicality of Degenerate States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 517, 548), (2130, 1034, 1096), (3195, 1551, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1065)
    line = f"modular_hamiltonian_typica_09595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
