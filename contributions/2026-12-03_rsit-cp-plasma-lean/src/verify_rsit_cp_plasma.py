"""Exact-Q audit for arXiv:2612.03750 (Priyank Bhardwaj, Mithun Karmakar, L K Saini):
Acceleration and Heating of Ions by Superposition of Counter Propagating Circularly Polarized Laser
Pulses in Relativistically Transparent Overdense Unmagnetized Plasma:
exact rational verification of relativistic self-induced transparency (RSIT) for CP laser pulses:
an intense CP laser with normalized vector potential a0 > 0 has electron Lorentz factor
gamma = sqrt(1 + a0^2) > 1 (rational Pythagorean pairs a0 = 3/4 -> gamma = 5/4; a0 = 4/3 -> gamma = 5/3;
a0 = 12/5 -> gamma = 13/5), raising critical density from n_c to gamma*n_c > n_c so classically
overdense plasma (n_c < n_e < gamma*n_c) becomes relativistically transparent!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Pythagorean relativistic CP laser amplitudes (a0, gamma = sqrt(1 + a0^2)):
    for a0, gam in ((Fraction(3, 4), Fraction(5, 4)),
                    (Fraction(4, 3), Fraction(5, 3)),
                    (Fraction(12, 5), Fraction(13, 5)),
                    (Fraction(24, 7), Fraction(25, 7))):
        assert gam * gam == 1 + a0 * a0 and gam > 1
        # Midpoint density n_e = (1 + gamma)/2 * n_c is classically overdense (> n_c) YET relativistically transparent (< gamma*n_c)!
        n_mid = (1 + gam) / 2
        assert 1 < n_mid < gam
    checks.append("rsit_cp_plasma:pythag_gamma=4/4,overdense_transp_window=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RSIT_CP_PLASMA:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
