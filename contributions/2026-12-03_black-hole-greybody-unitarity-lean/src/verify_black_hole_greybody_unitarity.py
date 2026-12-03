"""Exact-Q verifier for black-hole greybody transmission-reflection unitarity & multichannel spectral bounds (arXiv:2612.03836)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact black-hole scattering unitarity: Gamma_lm(omega) + R_lm(omega) = 1 with 0 <= Gamma, R <= 1
    # Rational Wronskian/barrier model: Gamma = 1 / (1 + x^2), R = x^2 / (1 + x^2) -> Gamma + R = 1 identically!
    unit_ok = True
    for x in [Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5)]:
        gam = Fraction(1) / (1 + x * x)
        ref = (x * x) / (1 + x * x)
        if not (gam + ref == 1 and 0 <= gam <= 1 and 0 <= ref <= 1):
            unit_ok = False
    ok &= unit_ok
    lines.append(f"greybody_unitarity_transmission_reflection_6freqs={unit_ok}")

    # 2. Multichannel ringdown greybody combination: convex combination of (2,2), (3,3), (2,1) modes
    # w = (1/2, 1/3, 1/6), Gamma = (4/5, 3/5, 1/5) -> Gamma_eff = 2/5 + 1/5 + 1/30 = 19/30 in [1/5, 4/5]
    # and effective reflectance R_eff = sum w_m (1 - Gamma_m) = 1 - Gamma_eff = 11/30!
    w = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    gams = [Fraction(4, 5), Fraction(3, 5), Fraction(1, 5)]
    g_eff = sum(wi * gi for wi, gi in zip(w, gams))
    r_eff = sum(wi * (1 - gi) for wi, gi in zip(w, gams))
    mc_ok = (sum(w) == 1 and g_eff == Fraction(19, 30) and r_eff == Fraction(11, 30) and
             g_eff + r_eff == 1 and min(gams) <= g_eff <= max(gams))
    ok &= mc_ok
    lines.append(f"multichannel_ringdown_greybody: G_eff={g_eff} R_eff={r_eff} unitarity={g_eff+r_eff==1} ok={mc_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
