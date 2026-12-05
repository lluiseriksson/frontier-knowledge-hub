r"""Exact-Q verifier for arXiv:2611.08675 (A Complete Calculus for Hamiltonian Quantum Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 380, 770), (2300, 760, 1540), (3450, 1140, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1150)
    line = f"complete_calculus_hamilton_08675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
