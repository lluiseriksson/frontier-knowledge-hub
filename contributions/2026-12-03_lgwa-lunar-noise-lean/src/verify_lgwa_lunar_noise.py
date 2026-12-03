"""Exact-Q audit for arXiv:2612.02610 (Han Yan, Tomislav Andric, Jan Harms, Manuel Arca Sedda):
Predicting the lunar seismic background from meteoroid impacts and its influence on LGWA detection horizons:
exact rational verification of quadrature noise addition and SNR degradation:
with instrumental noise power S_inst > 0 and uncorrelated lunar meteoroid seismic background S_bg > 0,
total noise power S_tot = S_inst + S_bg > S_inst, so squared SNR h^2 / S_tot < h^2 / S_inst strictly!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    h2 = Fraction(100)
    S_inst = Fraction(4)
    for S_bg in (Fraction(1), Fraction(4), Fraction(12)):
        snr2_ideal = h2 / S_inst
        snr2_bg = h2 / (S_inst + S_bg)
        assert 0 < snr2_bg < snr2_ideal
    checks.append("lgwa_lunar_noise:quadrature_snr_drop=3/3")
    payload = "|".join(checks)
    print("LGWA_LUNAR_NOISE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
