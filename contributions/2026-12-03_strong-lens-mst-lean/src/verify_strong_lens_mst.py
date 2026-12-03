"""Exact-Q audit for arXiv:2612.02902 (Marco Lombardi):
Hidden priors in strong-lensing likelihoods - The source position, the mass sheet, and a contrast likelihood:
exact rational verification of the Falco-Gorenstein-Shapiro Mass-Sheet Transformation (MST) degeneracy:
given lens deflection alpha(theta) with source beta == theta - alpha(theta), the transformed deflection
alpha_lam(theta) == lam * alpha(theta) + (1 - lam) * theta maps EVERY image position theta to the
rescaled source position beta_lam == theta - alpha_lam(theta) == lam * beta IDENTICALLY!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3 multiple images of the same source beta = 1/2 at observed angles theta_i with alpha_i = theta_i - beta:
    beta = Fraction(1, 2)
    thetas = [Fraction(-2), Fraction(1, 3), Fraction(5, 2)]
    alphas = [th - beta for th in thetas]
    # Apply arbitrary mass-sheet scaling lambda in {1/2, 4/5, 6/5, 3/2}:
    for lam in (Fraction(1, 2), Fraction(4, 5), Fraction(6, 5), Fraction(3, 2)):
        for th, al in zip(thetas, alphas):
            al_lam = lam * al + (1 - lam) * th
            beta_lam = th - al_lam
            assert beta_lam == lam * beta
    checks.append("strong_lens_mst:degeneracy_exact=12/12")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STRONG_LENS_MST:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
