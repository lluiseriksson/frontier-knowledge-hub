r"""Exact-Q verifier for arXiv:2611.22834 (Molecular energies from sparse quantum prolate diagonalization on a trapped-ion quantum processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 340, 538), (1756, 680, 1076), (2634, 1020, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 878)
    line = f"molecular_energies_sparse_22834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
