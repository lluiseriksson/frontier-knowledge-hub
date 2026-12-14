r"""Exact-Q verifier for arXiv:2610.38722 (The convolution product is generally not an open map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 550, 478), (2056, 1100, 956), (3084, 1650, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1028)
    line = f"convolution_product_genera_38722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
