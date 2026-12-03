"""Exact-Q audit for arXiv:2612.04075 (Zeyu Cai, Yutian Ren, Huasheng Xie, Chang Liu):
Frequency-selective initial-value calculation of Alfven eigenmodes and quasimodes with arbitrary
fast-ion distributions:
exact rational verification of the Lorentzian frequency-selective resolvent filter
G(omega; omega0, gamma) = 1 / ((omega - omega0)^2 + gamma^2):
strictly peaks at target frequency omega == omega0 with G_max == 1 / gamma^2, and suppresses any
off-resonance dominant mode at detuning d = |omega - omega0| > 0 by exact factor (d^2 + gamma^2)/gamma^2 > 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Lorentzian filter selectivity at target omega0 = 5, half-width gamma = 1/2:
    w0, gam = Fraction(5), Fraction(1, 2)
    g_peak = Fraction(1) / (gam * gam)  # 4
    for w in (Fraction(0), Fraction(3), Fraction(4), Fraction(9, 2), Fraction(6), Fraction(8)):
        g_w = Fraction(1) / ((w - w0) ** 2 + gam * gam)
        assert g_w < g_peak
        ratio = g_peak / g_w
        assert ratio == Fraction(1) + ((w - w0) / gam) ** 2 > 1
    checks.append("alfven_freq_select:lorentzian_suppression=6/6")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ALFVEN_FREQ_SELECT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
