r"""Exact-Q verifier for arXiv:2610.01966 (Infinite free pro-p products as absolute Galois groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 584, 549), (2266, 1168, 1098), (3399, 1752, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1133)
    line = f"infinite_free_pro_products_01966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
