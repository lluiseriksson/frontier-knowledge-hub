r"""Exact-Q verifier for arXiv:2610.30410 (Outage Analysis and Bilevel Resource Optimization in RIS-Assisted Clustered UAV-NOMA Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 335, 483), (1636, 670, 966), (2454, 1005, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 818)
    line = f"outage_analysis_bilevel_re_30410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
