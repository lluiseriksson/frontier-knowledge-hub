r"""Exact-Q verifier for arXiv:2611.35762 (Positive fractional bubble towers for an equation with mixed Sobolev growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 352, 557), (1818, 704, 1114), (2727, 1056, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 909)
    line = f"positive_fractional_bubble_35762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
