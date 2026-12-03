"""Exact-Q verifier for high-transparency Andreev bound-state energy & asymmetric DC-SQUID modulation (arXiv:2612.04316)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. High-transparency Andreev bound-state squared energy E_ABS^2 / Delta^2 = 1 - tau * sin^2(phi/2)
    # Bounds: 1 - tau <= E^2/Delta^2 <= 1; gap closes (E=0) at phi=pi iff ballistic tau=1!
    andreev_ok = True
    for tau in [Fraction(1, 2), Fraction(4, 5), Fraction(9, 10), Fraction(1)]:
        for s2 in [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
            e2 = 1 - tau * s2
            if not (1 - tau <= e2 <= 1):
                andreev_ok = False
    ballistic_close = (1 - Fraction(1) * Fraction(1) == 0)
    high_tr_gap = (1 - Fraction(9, 10) * Fraction(1) == Fraction(1, 10))
    ok &= (andreev_ok and ballistic_close and high_tr_gap)
    lines.append(f"andreev_abs_energy: bounds={andreev_ok} tau1_gap_closes={ballistic_close} tau09_min_e2={Fraction(1,10)}")

    # 2. DC-SQUID critical current squared I_c^2(Phi) = I1^2 + I2^2 + 2*I1*I2*cos(2*pi*Phi/Phi_0)
    # Bounded tightly in [(I1 - I2)^2, (I1 + I2)^2] across cos in [-1, 1]
    I1, I2 = Fraction(5), Fraction(3)
    ic2_min = I1 * I1 + I2 * I2 + 2 * I1 * I2 * Fraction(-1)  # 4 = (5-3)^2
    ic2_mid = I1 * I1 + I2 * I2 + 2 * I1 * I2 * Fraction(0)   # 34
    ic2_max = I1 * I1 + I2 * I2 + 2 * I1 * I2 * Fraction(1)   # 64 = (5+3)^2
    squid_ok = (ic2_min == (I1 - I2) ** 2 and ic2_max == (I1 + I2) ** 2 and ic2_min < ic2_mid < ic2_max)
    # Symmetric SQUID I1 = I2 = 4: exact zero critical current at half-flux quantum!
    sym_zero = (Fraction(4) ** 2 + Fraction(4) ** 2 - 2 * Fraction(4) * Fraction(4) == 0)
    ok &= (squid_ok and sym_zero)
    lines.append(f"dc_squid_modulation: asym_range=[{ic2_min},{ic2_max}] sym_half_flux_zero={sym_zero}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
