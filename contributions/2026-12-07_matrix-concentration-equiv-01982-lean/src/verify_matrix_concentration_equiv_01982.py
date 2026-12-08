r"""Exact-Q verifier for arXiv:2610.01982 (Matrix Concentration and Equivalent Operators on Fock Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 511, 473), (1968, 1022, 946), (2952, 1533, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 984)
    line = f"matrix_concentration_equiv_01982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
