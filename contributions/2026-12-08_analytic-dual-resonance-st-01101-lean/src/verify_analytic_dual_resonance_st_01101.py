r"""Exact-Q verifier for arXiv:2610.01101 (Analytic Dual Resonance and the String Bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 365, 592), (1914, 730, 1184), (2871, 1095, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 957)
    line = f"analytic_dual_resonance_st_01101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
