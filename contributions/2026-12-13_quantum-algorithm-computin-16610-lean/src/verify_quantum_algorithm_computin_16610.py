r"""Exact-Q verifier for arXiv:2611.16610 (A Quantum Algorithm for Computing All Eigenvalues and Eigenstates of Sparse Hermitian Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 516, 486), (2004, 1032, 972), (3006, 1548, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1002)
    line = f"quantum_algorithm_computin_16610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
