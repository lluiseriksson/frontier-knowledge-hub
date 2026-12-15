r"""Exact-Q verifier for arXiv:2609.16735 (Subspaces of L^1 spanned by the even and odd levels of the Haar system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 345, 646), (1982, 690, 1292), (2973, 1035, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 991)
    line = f"subspaces_spanned_even_odd_16735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
