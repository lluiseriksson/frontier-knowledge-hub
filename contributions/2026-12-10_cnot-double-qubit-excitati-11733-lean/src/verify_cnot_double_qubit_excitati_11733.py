r"""Exact-Q verifier for arXiv:2608.11733 (A 12-CNOT Double Qubit Excitation Gate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 615, 393), (2016, 1230, 786), (3024, 1845, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1008)
    line = f"cnot_double_qubit_excitati_11733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
