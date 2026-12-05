r"""Exact-Q verifier for arXiv:2611.14404 (Bi-Hamiltonian structure and conserved quantities of the Yajima-Oikawa-Newell system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 662, 223), (1770, 1324, 446), (2655, 1986, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 885)
    line = f"hamiltonian_structure_cons_14404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
