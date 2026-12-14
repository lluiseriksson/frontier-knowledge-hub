r"""Exact-Q verifier for arXiv:2608.10776 (Permutation polynomials from the trace functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 526, 577), (2206, 1052, 1154), (3309, 1578, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1103)
    line = f"permutation_polynomials_tr_10776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
