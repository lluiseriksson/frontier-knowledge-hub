"""Exact-Q audit for arXiv:2612.00392 (Zheheng Xu, Dominik Burghart Alvarez, Mithun Roy,
Rongxing Tang, Sadhvikas Addamane et al.):
Tunable dispersion engineering in thin active region mid-IR QCL combs:
exact rational verification of 1D Fourier thermal-resistance scaling R_th = d / (kappa * A)
and active-core temperature rise Delta_T = P_diss * R_th:
thinning the QCL active region from thickness d2 to d1 < d2 strictly lowers thermal resistance and
raises maximum continuous-wave (CW) power handling P_max = Delta_T_max / R_th by exact factor d2 / d1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Fourier conduction law: thinning QCL active core from d2 = 2 um to d1 = 1 um halves R_th & doubles P_max!
    kappa, A, dT_max = Fraction(5), Fraction(10), Fraction(100)
    d2, d1 = Fraction(2), Fraction(1)
    r2 = d2 / (kappa * A)
    r1 = d1 / (kappa * A)
    assert r1 < r2 and r2 / r1 == d2 / d1 == Fraction(2)
    pmax2 = dT_max / r2
    pmax1 = dT_max / r1
    assert pmax1 / pmax2 == d2 / d1 == Fraction(2) and pmax1 > pmax2
    checks.append("thin_qcl_comb:rth_halved=1/1,cw_pmax_doubled=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("THIN_QCL_COMB:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
