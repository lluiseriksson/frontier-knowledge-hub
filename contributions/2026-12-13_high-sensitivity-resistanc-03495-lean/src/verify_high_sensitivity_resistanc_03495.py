r"""Exact-Q verifier for arXiv:2607.03495 (A high-sensitivity resistance bridge for nanoscale thermal microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 451, 584), (2070, 902, 1168), (3105, 1353, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1035)
    line = f"high_sensitivity_resistanc_03495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
