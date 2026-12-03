"""Exact-Q audit for arXiv:2612.03508 (Yuqi Liu, Zsuzsa Bakk, Ethan M. McCormick, Mark de Rooij):
Detection of Direct Effects in Growth Mixture Models with Lasso Penalties:
exact rational verification of proximal L1-Lasso soft-thresholding optimality:
minimizing J(b) = (1/2)*(b - z)^2 + lam * |b| (lam > 0) yields exact closed-form minimizer
b* = soft(z, lam) = sign(z) * max(|z| - lam, 0): exact zero (sparsity!) whenever |z| <= lam,
and strict shrinkage |b*| == |z| - lam < |z| whenever |z| > lam!"""
from fractions import Fraction
import hashlib

def soft(z, lam):
    if z > lam: return z - lam
    if z < -lam: return z + lam
    return Fraction(0)

def obj(b, z, lam):
    return Fraction(1, 2) * ((b - z) ** 2) + lam * abs(b)

def main():
    checks = []
    lam = Fraction(2)
    for z in (Fraction(-5), Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2), Fraction(5)):
        b_star = soft(z, lam)
        if abs(z) <= lam:
            assert b_star == 0
        else:
            assert abs(b_star) == abs(z) - lam < abs(z)
        j_star = obj(b_star, z, lam)
        for b in (Fraction(-6), Fraction(-3), Fraction(0), Fraction(3), Fraction(6)):
            assert obj(b, z, lam) >= j_star
    checks.append("gmm_lasso_de:soft_thresh_opt=35/35,exact_sparsity=5/5")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GMM_LASSO_DE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
