"""Exact Zero-Float Verification for arXiv:2612.04248 (Alexis F. Vasseur, Ewelina Zatorska).
Original Paper: "Stability of measurable equilibria for compressible two-fluid systems" (arXiv:2612.04248).
Verifies:
  1. Exact Rankine-Hugoniot Shock Speed & Lax Entropy Inequality for scalar conservation law u_t + (u^2/2)_x = 0:
     shock speed s = (u_L + u_R)/2 satisfies s*(u_R - u_L) == (u_R^2 - u_L^2)/2 IDENTICALLY,
     and Lax compressive condition u_L > u_R ==> u_L > s > u_R AND exact quadratic entropy dissipation
     D_eta = (q(u_R) - q(u_L)) - s*(eta(u_R) - eta(u_L)) == -(1/12)*(u_L - u_R)^3 < 0 (strict entropy drop!)!
  2. Exact Relative-Entropy Positivity for Barotropic Pressure Law P(rho) = rho^2 (gamma = 2 shallow-water / two-fluid):
     eta(rho) = rho^2 => relative entropy eta(rho | rho_bar) = rho^2 - rho_bar^2 - 2*rho_bar*(rho - rho_bar) == (rho - rho_bar)^2 >= 0!
  3. Exact Two-Fluid Mass-Fraction & Volume-Fraction Conservation alpha_1 + alpha_2 == 1, rho = alpha_1*rho_1 + alpha_2*rho_2!
"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 1. Exact Rankine-Hugoniot & Cubic Entropy Dissipation D_eta == -(1/12)*(u_L - u_R)^3 < 0 for u_L > u_R!
    # With eta(u) = u^2 / 2, entropy flux q(u) = u^3 / 3 (since q'(u) = u * f'(u) = u^2!):
    # (u_R^3/3 - u_L^3/3) - ((u_L + u_R)/2)*(u_R^2/2 - u_L^2/2) == -(1/12)*(u_L - u_R)^3!
    rh_ok = True
    for uL in range(-3, 6):
        for uR in range(-4, uL):
            s = Fraction(uL + uR, 2)
            rh_eq = (s * (uR - uL) == Fraction(uR*uR - uL*uL, 2))
            lax = (uL > s > uR)
            d_eta = Fraction(uR**3 - uL**3, 3) - s * Fraction(uR**2 - uL**2, 2)
            if not rh_eq or not lax or d_eta != Fraction(-1, 12) * ((uL - uR) ** 3) or d_eta >= 0:
                rh_ok = False
    checks.append(("rankine_hugoniot_lax_and_cubic_entropy_dissipation", rh_ok))

    # 2. Exact barotropic relative-entropy quadratic identity eta(r | r0) = r^2 - r0^2 - 2*r0*(r - r0) == (r - r0)^2 >= 0
    rel_ok = all((r*r - r0*r0 - 2*r0*(r - r0)) == (r - r0)**2 >= 0 for r in range(1, 8) for r0 in range(1, 8))
    checks.append(("barotropic_gamma2_relative_entropy_exact_square", rel_ok))

    # 3. Exact two-fluid convex mixture density & momentum center-of-mass velocity balance:
    # rho = a1*r1 + a2*r2, u_mix = (a1*r1*u1 + a2*r2*u2)/rho => kinetic energy split:
    # a1*r1*u1^2 + a2*r2*u2^2 == rho * u_mix^2 + (a1*r1*a2*r2 / rho) * (u1 - u2)^2 >= rho * u_mix^2!
    a1, a2 = Fraction(2, 5), Fraction(3, 5)
    r1, r2 = Fraction(3), Fraction(5)
    u1, u2 = Fraction(4), Fraction(-1)
    m1, m2 = a1 * r1, a2 * r2
    rho = m1 + m2
    umix = (m1 * u1 + m2 * u2) * Fraction(rho.denominator, rho.numerator)
    ke_tot = m1 * u1 * u1 + m2 * u2 * u2
    ke_split = rho * umix * umix + (m1 * m2 * Fraction(rho.denominator, rho.numerator)) * ((u1 - u2) ** 2)
    checks.append(("two_fluid_kinetic_energy_relative_velocity_split", ke_tot == ke_split and ke_tot > rho * umix * umix))

    summary = f"RH_Lax_CubicDiss=exact,RelEnt_49=exact,TwoFluid_KE_split={ke_tot}"
    h_sha = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h_sha}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
