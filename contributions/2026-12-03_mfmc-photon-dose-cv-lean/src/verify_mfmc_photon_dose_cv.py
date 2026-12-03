"""Exact-Q audit for arXiv:2612.03922 (Clark, Hajnal, Hussein, Lourenco, Pryer):
Multifidelity Monte Carlo (MFMC) control-variate optimal coefficient alpha* = Cov/Var_L
and exact (1 - rho^2) variance reduction for photon radiotherapy dose functionals."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # High-fidelity variance vH = 25, low-fidelity variance vL = 16, covariance cov = 16
    # Correlation rho = cov / sqrt(vH*vL) = 16 / 20 = 4/5 -> rho^2 = 16/25
    vH, vL, cov = Fraction(25), Fraction(16), Fraction(16)
    alpha_star = cov / vL  # 1
    var_opt = vH - 2 * alpha_star * cov + alpha_star**2 * vL
    assert alpha_star == 1 and var_opt == 9
    assert var_opt / vH == Fraction(9, 25) == 1 - Fraction(16, 25)
    # Any perturbed alpha != 1 yields strictly higher variance:
    for a in [Fraction(0), Fraction(1, 2), Fraction(3, 2), Fraction(2)]:
        va = vH - 2 * a * cov + a**2 * vL
        assert va - var_opt == (a - alpha_star)**2 * vL > 0
    checks.append(f"alpha*={alpha_star},var:{vH}->{var_opt},factor={var_opt/vH}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MFMC_PHOTON_DOSE_CV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
