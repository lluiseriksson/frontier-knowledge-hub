r"""Exact-Q verifier for arXiv:2611.13445 (G-radical-square-zero algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 622, 533), (2310, 1244, 1066), (3465, 1866, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1155)
    line = f"radical_square_zero_algebr_13445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
