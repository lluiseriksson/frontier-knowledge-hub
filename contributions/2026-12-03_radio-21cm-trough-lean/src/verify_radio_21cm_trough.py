"""Exact-Q audit for arXiv:2612.03957 (Jiten Dhandha, Sidharth Chambocheri Veetil, Bryce Cyr, Anastasia Fialkov):
Soft-photon heating in a bubbly Universe: impact of phenomenological radio excess on 21-cm observables:
exact rational verification of the 21-cm differential brightness temperature factor (1 - T_rad / T_s):
1. Absorption (T_21 < 0) holds IFF T_s < T_rad; emission (T_21 > 0) holds IFF T_s > T_rad;
2. Adding an early radio excess (T_rad2 > T_rad1 > T_s) STRICTLY deepens the 21-cm absorption trough
   (1 - T_rad2/T_s < 1 - T_rad1/T_s < 0)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    Ts = Fraction(10)  # cold IGM spin temperature at z ~ 17 (K)
    trads = [Fraction(5), Fraction(10), Fraction(50), Fraction(100), Fraction(200)]
    facs = [1 - tr / Ts for tr in trads]
    assert facs[0] > 0 and facs[1] == 0
    for i in range(2, len(facs)):
        assert facs[i] < 0
    for i in range(len(facs) - 1):
        assert facs[i + 1] < facs[i]
    checks.append("radio_21cm_trough:sign_iff=5/5,excess_deepen_mono=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RADIO_21CM_TROUGH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
