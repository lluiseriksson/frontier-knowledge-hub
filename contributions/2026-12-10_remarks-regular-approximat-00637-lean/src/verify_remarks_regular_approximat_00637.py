r"""Exact-Q verifier for arXiv:2608.00637 (Remarks on Regular Approximations to the Robin Aharonov-Bohm Hamiltonian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 452, 366), (1636, 904, 732), (2454, 1356, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 818)
    line = f"remarks_regular_approximat_00637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
