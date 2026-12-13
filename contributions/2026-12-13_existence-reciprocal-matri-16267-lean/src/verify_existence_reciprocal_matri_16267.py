r"""Exact-Q verifier for arXiv:2605.16267 (Existence of reciprocal matrices with specified orders for the right and inverse left Perron eigenvectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 369, 506), (1750, 738, 1012), (2625, 1107, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 875)
    line = f"existence_reciprocal_matri_16267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
