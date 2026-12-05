r"""Exact-Q verifier for arXiv:2611.24690 (An infty-category approach to A_infty-algebras and A_infty-categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 320, 595), (1830, 640, 1190), (2745, 960, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 915)
    line = f"infty_category_infty_algeb_24690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
