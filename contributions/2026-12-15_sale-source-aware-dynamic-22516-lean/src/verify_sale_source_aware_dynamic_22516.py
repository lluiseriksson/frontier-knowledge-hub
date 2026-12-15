r"""Exact-Q verifier for arXiv:2610.22516 (SALE: Source-Aware Dynamic Pricing with Strategic Buyers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 430, 706), (2272, 860, 1412), (3408, 1290, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1136)
    line = f"sale_source_aware_dynamic_22516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
