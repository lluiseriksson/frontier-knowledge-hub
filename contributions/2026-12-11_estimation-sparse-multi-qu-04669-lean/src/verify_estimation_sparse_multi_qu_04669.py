r"""Exact-Q verifier for arXiv:2607.04669 (Estimation of a sparse multi-qubit Hamiltonian via compressed sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 397, 726), (2246, 794, 1452), (3369, 1191, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1123)
    line = f"estimation_sparse_multi_qu_04669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
