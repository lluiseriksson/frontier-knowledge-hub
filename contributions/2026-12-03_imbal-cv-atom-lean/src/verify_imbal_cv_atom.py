"""Exact-Q audit for arXiv:2612.00668 (Yuntao Lu, Yunrui Qiu, Pinchen Xie):
Reconstruction versus Neighborhood Preservation in Learning Collective Variables from Imbalanced
Atomistic Ensembles:
exact rational verification of two-state imbalanced mixture variance collapse:
for metastable states at means mu1 != mu2 with population weights (p, 1 - p), between-state
variance Var_B(p) = p*(1 - p)*(mu1 - mu2)^2 strictly maximizes at balanced p = 1/2 (1/4 * d^2)
and shrinks arbitrarily small (< p * d^2) for rare-state weight p << 1/2 (causing reconstruction
autoencoders/PCA to ignore the rare transition coordinate!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    d_sq = Fraction(16)  # (mu2 - mu1)^2 = 4^2 = 16
    var_bal = Fraction(1, 4) * d_sq  # 4
    # Strictly increases as p moves from rare minority (1/100) toward balanced (1/2):
    ps = [Fraction(1, 100), Fraction(1, 20), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)]
    vars_b = [p * (1 - p) * d_sq for p in ps]
    for i in range(len(vars_b) - 1):
        assert vars_b[i] < vars_b[i + 1] <= var_bal
    # At 1% minority population, between-state variance is < 4% of balanced variance (99/2500 vs 1/4)!
    assert vars_b[0] / var_bal == Fraction(99, 2500) < Fraction(1, 25)
    checks.append("imbal_cv_atom:var_collapse_mono=4/4,rare_1pct_ratio=99/2500")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("IMBAL_CV_ATOM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
