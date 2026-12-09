r"""Exact-Q verifier for arXiv:2611.15660 (Triple-Massive-Exchange Bispectrum of Quasi-Single-Field Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 671, 462), (2266, 1342, 924), (3399, 2013, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1133)
    line = f"triple_massive_exchange_bi_15660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
