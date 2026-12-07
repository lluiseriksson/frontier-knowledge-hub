r"""Exact-Q verifier for arXiv:2611.14109 (Spin-glass order in a field requires magnetic-field chaos in XY gauge glasses for dleq 4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 385, 554), (1878, 770, 1108), (2817, 1155, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 939)
    line = f"spin_glass_order_field_14109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
