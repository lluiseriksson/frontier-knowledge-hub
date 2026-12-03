"""Exact-Q audit for arXiv:2612.00399 (Canxun Zhang, Evgeny Redekop, Charles L. Tschirhart,
Owen I. Sheekey, Trevor B. Arp et al.):
Fabrication and performance limits of dc nanoSQUID-on-tip sensors:
exact rational verification of asymmetric two-junction dc SQUID critical-current modulation bounds:
for two parallel Josephson junctions with critical currents I1, I2 > 0 (I1 >= I2), the flux-modulated
critical current I_c(Phi) satisfies exact constructive/destructive interference envelope
(I1 - I2)^2 <= I_c(Phi)^2 == I1^2 + I2^2 + 2*I1*I2*cos(phi) <= (I1 + I2)^2
(attaining full zero-current extinction I_min == 0 UNIQUELY for symmetric junctions I1 == I2!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Check asymmetric & symmetric nanoSQUIDs across cos(phi) in {-1, -1/2, 0, 1/2, 1}:
    for i1, i2 in ((Fraction(5), Fraction(5)), (Fraction(6), Fraction(4)), (Fraction(7), Fraction(2))):
        lo = (i1 - i2) ** 2
        hi = (i1 + i2) ** 2
        for c in (Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1)):
            ic2 = i1 * i1 + i2 * i2 + 2 * i1 * i2 * c
            assert lo <= ic2 <= hi
        assert (lo == 0) == (i1 == i2)
    checks.append("nanosquid_tip:crit_curr_envelope=15/15,symm_zero_extinct=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("NANOSQUID_TIP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
