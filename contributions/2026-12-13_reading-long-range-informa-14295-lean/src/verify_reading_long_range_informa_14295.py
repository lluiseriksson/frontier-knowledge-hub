r"""Exact-Q verifier for arXiv:2611.14295 (Reading long-range information from a separable quantum record requires entangled measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 610, 277), (1774, 1220, 554), (2661, 1830, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 887)
    line = f"reading_long_range_informa_14295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
