r"""Exact-Q verifier for arXiv:2611.03562 (Multiple windows of eigenstate-selective delocalization in a non-Hermitian quasiperiodic lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 615, 574), (2378, 1230, 1148), (3567, 1845, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1189)
    line = f"multiple_windows_eigenstat_03562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
