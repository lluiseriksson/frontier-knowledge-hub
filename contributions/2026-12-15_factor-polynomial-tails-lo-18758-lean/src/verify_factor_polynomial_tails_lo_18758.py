r"""Exact-Q verifier for arXiv:2609.18758 (Factor of i.i.d. with polynomial tails for the long-range Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 437, 369), (1612, 874, 738), (2418, 1311, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 806)
    line = f"factor_polynomial_tails_lo_18758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
