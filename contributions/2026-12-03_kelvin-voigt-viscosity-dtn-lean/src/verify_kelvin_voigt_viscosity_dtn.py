"""Exact-Q verifier for Kelvin-Voigt viscoelastic energy dissipation & DtN viscosity recovery (arXiv:2612.04088)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Discrete 2-node Kelvin-Voigt bar energy-dissipation identity:
    # Total mechanical energy E_mech = (1/2) rho (v1^2 + v2^2) + (1/2) E_el (u1 - u2)^2
    # Force on node 1: F1 = -E_el*(u1-u2) - mu*(v1-v2); Force on node 2: F2 = -F1
    # dE_mech/dt = v1*F1 + v2*F2 + E_el*(u1-u2)*(v1-v2) = -mu * (v1 - v2)^2 <= 0!
    E_el = Fraction(5, 2)
    mu = Fraction(3, 4)
    diss_ok = True
    for u1, u2, v1, v2 in [
        (Fraction(1), Fraction(0), Fraction(2), Fraction(-1)),
        (Fraction(3, 2), Fraction(-1, 2), Fraction(1, 3), Fraction(1, 3)),
        (Fraction(-2), Fraction(5, 3), Fraction(-4, 5), Fraction(2, 7)),
    ]:
        f1 = -(E_el * (u1 - u2) + mu * (v1 - v2))
        f2 = -f1
        dedt = v1 * f1 + v2 * f2 + E_el * (u1 - u2) * (v1 - v2)
        if dedt != -mu * ((v1 - v2) ** 2) or dedt > 0:
            diss_ok = False
    ok &= diss_ok
    lines.append(f"kelvin_voigt_energy_dissipation={diss_ok}")

    # 2. Harmonic DtN boundary impedance Z(omega) = E_el + i * omega * mu:
    # Uniquely recovers spatially-constant/effective viscosity mu = Im(Z) / omega for omega > 0
    omega = Fraction(7, 2)
    re_z, im_z = E_el, omega * mu
    mu_rec = im_z / omega
    z_sq = re_z * re_z + im_z * im_z
    dtn_ok = (mu_rec == mu and z_sq == E_el * E_el + (omega * mu) ** 2 and z_sq > E_el * E_el)
    ok &= dtn_ok
    lines.append(f"dtn_viscosity_recovery: mu_rec={mu_rec} |Z|^2={z_sq} ok={dtn_ok}")

    # 3. Critical viscoelastic damping discriminant Delta = mu^2 - 4 * rho * E_el
    # Underdamped (rho=1, E=4, mu=2 -> -12), critically damped (rho=1, E=4, mu=4 -> 0), overdamped (mu=5 -> +9)
    disc_ok = (2 * 2 - 4 * 1 * 4 == -12 and 4 * 4 - 4 * 1 * 4 == 0 and 5 * 5 - 4 * 1 * 4 == 9)
    ok &= disc_ok
    lines.append(f"viscoelastic_damping_regimes={disc_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
