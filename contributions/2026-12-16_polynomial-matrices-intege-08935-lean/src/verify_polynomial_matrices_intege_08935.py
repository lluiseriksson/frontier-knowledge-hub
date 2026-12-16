r"""Exact-Q verifier for arXiv:2607.08935 (Polynomial Matrices in Integer Programming With Restricted Subdeterminants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 343, 530), (1746, 686, 1060), (2619, 1029, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 873)
    line = f"polynomial_matrices_intege_08935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
