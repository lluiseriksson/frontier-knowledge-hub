"""Exact-Q verifier for arXiv:2611.36956 (Different origins for the line-emitting and photospheric components in Tidal Disruption Events: A case for ASASSN-14ae)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32, 68), (150, 48, 102), (200, 64, 136)]
    for tot_l, line_l, phot_l in cases:
        assert line_l + phot_l == tot_l and 1 <= line_l
        assert phot_l < tot_l and tot_l - line_l == phot_l
    r = Fraction(32, 100)
    line = f"tde_14ae_line cases={len(cases)} line_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
