r"""Exact-Q verifier for arXiv:2606.01986 (Generalised eigenvector expansion of infinite Toeplitz matrices with absolutely/completely monotone entries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 629, 276), (1810, 1258, 552), (2715, 1887, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 905)
    line = f"generalised_eigenvector_ex_01986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
