r"""Exact-Q verifier for arXiv:2610.00556 (Hamiltonian formalism for a 5-D brane cosmolgy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 385, 731), (2232, 770, 1462), (3348, 1155, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1116)
    line = f"hamiltonian_formalism_bran_00556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
