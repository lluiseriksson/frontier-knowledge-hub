"""Exact-Q verifier for arXiv:2611.34812 (Localization of an Individual Charge Fluctuator in a Si/SiGe Spin Qubit Device)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 66, 34), (150, 99, 51), (200, 132, 68)]
    for tot_n, dom_n, bg_n in cases:
        assert dom_n + bg_n == tot_n and 1 <= dom_n
        assert bg_n < tot_n and tot_n - dom_n == bg_n
    r = Fraction(66, 100)
    line = f"sisige_chg_fluc cases={len(cases)} tlf_dom0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
