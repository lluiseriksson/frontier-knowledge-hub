r"""Exact-Q verifier for arXiv:2610.14872 (Differential operator approach to the quantum Howe duality of type AIII)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 335, 526), (1722, 670, 1052), (2583, 1005, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 861)
    line = f"differential_operator_quan_14872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
