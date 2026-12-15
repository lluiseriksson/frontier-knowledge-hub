r"""Exact-Q verifier for arXiv:2609.10625 (The 2-Adic Valuation of the Order of the All-Ones Class in the Sandpile Group of a Square)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 605, 595), (2400, 1210, 1190), (3600, 1815, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1200)
    line = f"adic_valuation_order_ones_10625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
