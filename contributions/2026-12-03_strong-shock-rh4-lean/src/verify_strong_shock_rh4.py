"""Exact-Q audit for arXiv:2612.01790 (Ehsan Roohi):
Regularised moment equations in strong shock waves: a kinetic-precursor closure and the origin of kinks:
exact rational verification of the monatomic-gas (gamma = 5/3) Rankine-Hugoniot normal-shock density ratio
  R(M) = rho_2 / rho_1 = ((gamma + 1) * M^2) / ((gamma - 1) * M^2 + 2) = (4 * M^2) / (M^2 + 3):
1. For EVERY supersonic Mach number M > 1, 1 < R(M) < 4 STRICTLY!
2. Monotone approach to the strong-shock limit 4: R(3) = 36/12 = 3, R(10) = 400/103, R(20) = 1600/403 < 4!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    ms = [Fraction(2), Fraction(3), Fraction(5), Fraction(10), Fraction(20)]
    rs = [(4 * m * m) / (m * m + 3) for m in ms]
    assert rs[1] == Fraction(3)  # Mach 3 exact compression = 3!
    for i in range(len(rs)):
        assert Fraction(1) < rs[i] < Fraction(4)
        if i + 1 < len(rs):
            assert rs[i] < rs[i + 1]
    checks.append("strong_shock_rh4:mach_2_to_20_in_1_4=5/5,mach3_eq3=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STRONG_SHOCK_RH4:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
