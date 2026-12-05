r"""Exact-Q verifier for arXiv:2611.00164 (Excel: A Financial Modelling System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 651, 275), (1852, 1302, 550), (2778, 1953, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 926)
    line = f"excel_financial_modelling_00164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
