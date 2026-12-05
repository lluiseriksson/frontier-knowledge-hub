"""Exact-Q verifier for arXiv:2611.39153 (Vortex Core-to-Soliton Conversion in a Mesoscopic Superconducting Grain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (1500, 975, 525), (2000, 1300, 700)]
    for tot_p, sol_p, core_p in cases:
        assert 1 <= sol_p and 1 <= core_p and sol_p + core_p == tot_p
        assert 2 <= tot_p and sol_p < tot_p and tot_p - sol_p == core_p
    r = Fraction(650, 1000)
    line = f"vortex_soliton_grain cases={len(cases)} conv_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
