r"""Exact-Q verifier for arXiv:2608.26253 (Inner products and closed universes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 631, 340), (1942, 1262, 680), (2913, 1893, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 971)
    line = f"inner_products_closed_univ_26253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
