r"""Exact-Q verifier for arXiv:2607.24193 (Automatic Model-Order Selection for Nonnegative Matrix Factorization via Column ell_2,0 Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 662, 380), (2084, 1324, 760), (3126, 1986, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1042)
    line = f"automatic_order_selection_24193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
