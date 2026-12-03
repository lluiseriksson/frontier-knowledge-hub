"""Exact-Q audit for arXiv:2612.02601 (Prakash Gaikwad, Martin G. Haehnelt, James S. Bolton, Yongda Zhu, George D. Becker et al.):
Reconciling mean free path measurements from Ly-continuum profile and Ly-alpha forest at the end of reionization:
exact rational verification of ionizing-photon optical-depth scaling tau(D) = D / lambda_mfp:
an 11-fold decline in mean free path lambda_mfp (e.g. from z=5.08 to z=5.93) multiplies the
Ly-continuum optical depth tau over fixed path D by exact factor 11, and exact additive
opacity composition 1/lambda_tot == 1/lambda_1 + 1/lambda_2 strictly satisfies lambda_tot < min(lambda_1, lambda_2)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    D = Fraction(110)
    lam_lo, lam_hi = Fraction(10), Fraction(110)  # 11x decline!
    assert (D / lam_lo) / (D / lam_hi) == Fraction(11)
    # Parallel opacity harmonic combination: 1/lam_tot = 1/l1 + 1/l2 -> lam_tot = l1*l2/(l1+l2) < min(l1, l2):
    for l1, l2 in ((Fraction(10), Fraction(30)), (Fraction(15), Fraction(25))):
        ltot = (l1 * l2) / (l1 + l2)
        assert ltot < min(l1, l2)
    checks.append("reion_lyc_mfp:11x_tau_boost=1/1,harmonic_mfp_cap=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("REION_LYC_MFP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
