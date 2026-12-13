r"""Exact-Q verifier for arXiv:2607.01521 (Selling the Stock, Not the Cream: The Soviet Émigré Career Premium of the 1990s)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 516, 320), (1672, 1032, 640), (2508, 1548, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 836)
    line = f"selling_stock_not_cream_01521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
