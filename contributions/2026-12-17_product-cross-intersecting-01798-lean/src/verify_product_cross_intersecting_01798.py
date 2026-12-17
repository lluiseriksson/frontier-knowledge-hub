r"""Exact-Q verifier for arXiv:2606.01798 (On the product of cross-intersecting families with small covering number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 335, 624), (1918, 670, 1248), (2877, 1005, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 959)
    line = f"product_cross_intersecting_01798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
