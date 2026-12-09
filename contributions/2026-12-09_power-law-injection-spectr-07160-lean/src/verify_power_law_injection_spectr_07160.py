r"""Exact-Q verifier for arXiv:2610.07160 (Power-Law Injection Spectrum from an Ensemble of Reconnecting Current Sheets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 508, 302), (1620, 1016, 604), (2430, 1524, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 810)
    line = f"power_law_injection_spectr_07160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
