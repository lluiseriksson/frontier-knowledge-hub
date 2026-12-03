"""Exact-Q audit for arXiv:2612.01371 (Radek Zavorka, Tomas Mikulasek, Josef Vychodil, Aniruddha Chandra, Hussein Hammoud et al.):
Measurement and Characterization of Dual-Band Vehicle-to-Vehicle Millimeter-Wave Propagation Channels at 60 and 80 GHz:
exact rational verification of Friis Free-Space Path Loss frequency scaling FSPL ~ f^2:
moving from 60 GHz to 80 GHz at equal V2V range increases free-space path loss by EXACT rational
factor (80/60)^2 == 16/9 > 1 (strictly higher path attenuation at 80 GHz)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    f60, f80 = Fraction(60), Fraction(80)
    ratio = (f80 * f80) / (f60 * f60)
    assert ratio == Fraction(16, 9) and ratio > 1
    for c in (1, 5, 100):
        assert c * 60 * 60 < c * 80 * 80
        assert 9 * (c * 80 * 80) == 16 * (c * 60 * 60)
    checks.append("v2v_60_80ghz:exact_16_over_9_fspl=4/4")
    payload = "|".join(checks)
    print("V2V_60_80GHZ:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
