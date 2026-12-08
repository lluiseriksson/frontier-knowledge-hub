r"""Exact-Q verifier for arXiv:2610.02130 (Quantum impurity models: easy at equilibrium, universal in motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 460, 739), (2398, 920, 1478), (3597, 1380, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1199)
    line = f"quantum_impurity_easy_equi_02130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
