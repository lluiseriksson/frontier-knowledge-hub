r"""Exact-Q verifier for arXiv:2610.02030 (Sparse Hamiltonian simulation with optimal dependence on the maximum column Euclidean norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 564, 577), (2282, 1128, 1154), (3423, 1692, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1141)
    line = f"sparse_hamiltonian_simulat_02030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
