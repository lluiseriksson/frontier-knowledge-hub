"""Zero-float exact-Q verifier for arXiv:2612.11482 (Gaussian DRCP & Wasserstein-2 Bounds)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Exact rational squared Wasserstein-2 perception cost (sigma_X - sigma_Xhat)^2
    sigma_X = Fraction(1, 1)
    for sigma_hat in (Fraction(1, 2), Fraction(3, 5), Fraction(4, 5), Fraction(1, 1)):
        w2_sq = (sigma_X - sigma_hat) ** 2
        assert w2_sq >= Fraction(0)
        # Classical correlation MSE lower bound when rho <= 1: E[(X - Xhat)^2] >= (sigma_X - sigma_hat)^2
        rho = Fraction(3, 4)
        mse = sigma_X ** 2 + sigma_hat ** 2 - 2 * rho * sigma_X * sigma_hat
        assert mse >= w2_sq
        records.append({"sigma_hat": str(sigma_hat), "w2_sq": str(w2_sq), "mse": str(mse)})

    # 2. Perfect-perception D(R, 0) = 2*sigma^2 * (1 - gamma) vs classical D(R) = sigma^2*(1 - gamma^2)
    # Using exact rational correlation sqrt(1 - 2^{-2R}) = gamma in Q: (e.g. 3/5, 4/5, 5/13, 12/13)
    for gamma in (Fraction(3, 5), Fraction(4, 5), Fraction(12, 13)):
        D_classical = sigma_X ** 2 * (1 - gamma ** 2)
        D_perfect_perc = 2 * (sigma_X ** 2) * (1 - gamma)
        # D(R) <= D(R, 0) <= 2*D(R) (Theis-Wagner 2x perception penalty bound!)
        assert D_classical <= D_perfect_perc <= 2 * D_classical
        records.append({"gamma": str(gamma), "D_R": str(D_classical), "D_R_0": str(D_perfect_perc)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
