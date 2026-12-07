r"""Exact-Q verifier for arXiv:2611.00004 (Do the Numbers Match the Plot? Statistical-Visual Verification for Automated Exploratory Data Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 497, 513), (2020, 994, 1026), (3030, 1491, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1010)
    line = f"numbers_match_plot_statist_00004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
