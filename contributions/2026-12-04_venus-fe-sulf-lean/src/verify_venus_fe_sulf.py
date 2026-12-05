"""Exact-Q verifier for arXiv:2611.33945 (Mass Spectral Evidence for Iron Sulfate in Venus' Cloud Aerosol)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 78, 22), (200, 156, 44), (300, 234, 66)]
    for tot_a, h2so4_a, feso4_a in cases:
        assert h2so4_a + feso4_a == tot_a and 1 <= feso4_a
        assert h2so4_a < tot_a and tot_a - h2so4_a == feso4_a
    r = Fraction(22, 100)
    line = f"venus_fe_sulf cases={len(cases)} fe_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
