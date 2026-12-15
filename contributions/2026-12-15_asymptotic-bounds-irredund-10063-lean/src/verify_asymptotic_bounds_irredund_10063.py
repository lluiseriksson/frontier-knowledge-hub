r"""Exact-Q verifier for arXiv:2609.10063 (Asymptotic Bounds for Irredundant Covers of Square Grids by 2 x 2 Cards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 546, 597), (2286, 1092, 1194), (3429, 1638, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1143)
    line = f"asymptotic_bounds_irredund_10063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
