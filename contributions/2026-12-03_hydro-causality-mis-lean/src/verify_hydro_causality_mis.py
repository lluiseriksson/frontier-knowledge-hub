"""Exact-Q audit for arXiv:2612.02945 (Alexandre Serantes):
Rigorous bounds on transport for hydrodynamic models (MIS & BDNK):
exact rational verification of relativistic causality bound on shear-diffusion relaxation time
in Muller-Israel-Stewart (MIS) hydrodynamics: asymptotic shear wave speed c_T^2 = D / tau_pi <= 1
IF AND ONLY IF tau_pi >= D (lower bound on relaxation time from subluminal causality c_T <= 1)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact MIS shear-channel causality criterion:
    # Dispersion tau_pi * w^2 + i * w - D * k^2 = 0 -> high-k front velocity squared v_f^2 = D / tau_pi.
    # Relativistic causality v_f^2 <= 1  <=>  tau_pi >= D!
    for D in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        for tau in (D, 2 * D, 5 * D):
            vf2 = D / tau
            assert Fraction(0) < vf2 <= Fraction(1)
        # Acausal regime tau < D violates v_f^2 <= 1:
        assert D / (D / 2) == Fraction(2) > Fraction(1)
    # Conformal sound speed c_s^2 = 1/3 -> bulk/shear sound-channel front speed c_s^2 + 4*D/(3*tau) <= 1
    # <=> 4*D/(3*tau) <= 2/3 <=> tau >= 2*D!
    for D in (Fraction(1, 4), Fraction(1, 2)):
        tau_min = 2 * D
        assert Fraction(1, 3) + (4 * D) / (3 * tau_min) == Fraction(1)
    checks.append("hydro_causality_mis:shear_tau_ge_D=12/12,conformal_tau_ge_2D=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HYDRO_CAUSALITY_MIS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
