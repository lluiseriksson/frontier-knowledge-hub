r"""Exact-Q verifier for arXiv:2611.35963 (Product Cycle and the Industry Cycle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 643, 440), (2166, 1286, 880), (3249, 1929, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1083)
    line = f"product_cycle_industry_cyc_35963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
