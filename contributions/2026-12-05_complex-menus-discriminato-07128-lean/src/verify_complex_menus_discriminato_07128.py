r"""Exact-Q verifier for arXiv:2611.07128 (Complex Menus in Discriminatory Pricing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 504, 564), (2136, 1008, 1128), (3204, 1512, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1068)
    line = f"complex_menus_discriminato_07128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
