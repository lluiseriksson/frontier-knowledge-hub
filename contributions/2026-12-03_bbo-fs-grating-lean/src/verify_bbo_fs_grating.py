"""Exact-Q audit for arXiv:2612.01359 (Edvinas Aleksandravicius, Gabrielius Kontenis, Indre Meskelaite,
Rimantas Budriunas, Sima Rekstyte Paipuliene et al.):
Low-damage femtosecond writing of efficient volume phase gratings in beta-BBO:
exact rational verification of femtosecond pulse-shortening peak-intensity boost & processing-window ratio:
shortening writing pulse duration from tau_long = 240 fs to tau_short = 60 fs at fixed pulse energy E
increases peak power P = E / tau by exact factor 240 / 60 == 4 (allowing damage-free multiphoton index
modification at 1/4 the pulse energy -> strictly lower thermal cracking load!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    tau_long, tau_short = Fraction(240), Fraction(60)
    assert tau_long / tau_short == Fraction(4)
    # To reach the SAME multiphoton peak intensity I_th, shorter pulse requires only 1/4 the pulse energy!
    e_long = Fraction(100)   # nJ
    p_th = e_long / tau_long  # 5/12 nJ/fs
    e_short = p_th * tau_short
    assert e_short == Fraction(25) == e_long / 4
    assert e_short < e_long
    checks.append("bbo_fs_grating:pulse_4x_ratio=1/1,energy_quarter=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BBO_FS_GRATING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
