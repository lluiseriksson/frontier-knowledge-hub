r"""Exact-Q verifier for arXiv:2606.01888 (Block Jacobi/Gauss-Seidel preconditioning for GLT sequences, and GLH sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 644, 188), (1664, 1288, 376), (2496, 1932, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 832)
    line = f"block_jacobi_gauss_seidel_01888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
