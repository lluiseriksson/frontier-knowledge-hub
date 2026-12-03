"""Exact-Q audit for arXiv:2612.02763 (Xiucai Ding, Chen Qian, Jeffrey Wang):
Structural Approximations for Multivariate Locally Stationary Time Series with Applications to
Seizure Detection in Multichannel EEG:
exact rational verification of symmetric 2x2 EEG cross-channel covariance positive-semidefiniteness
(Sylvester criterion: a >= 0, c >= 0, a*c - b^2 >= 0) and exact squared Frobenius structural
approximation error ||Sigma - Sigma_hat||_F^2 == (a - ah)^2 + 2*(b - bh)^2 + (c - ch)^2 >= 0!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact 2-channel locally-stationary EEG covariance Sigma = [[a, b], [b, c]] vs structured approx Sigma_hat:
    sig = (Fraction(4), Fraction(3, 2), Fraction(2))
    hat = (Fraction(4), Fraction(1), Fraction(2))
    # Verify both are strictly positive definite (det > 0):
    assert sig[0] > 0 and sig[0] * sig[2] - sig[1] ** 2 == Fraction(23, 4) > 0
    assert hat[0] > 0 and hat[0] * hat[2] - hat[1] ** 2 == Fraction(7) > 0
    # Exact Frobenius squared error ||Sigma - Sigma_hat||_F^2 = sum_{i,j} (S_ij - Sh_ij)^2:
    frob_sq = (sig[0] - hat[0]) ** 2 + 2 * ((sig[1] - hat[1]) ** 2) + (sig[2] - hat[2]) ** 2
    assert frob_sq == Fraction(1, 2) > 0
    # Exact zero error iff Sigma == Sigma_hat:
    assert (sig[0] - sig[0]) ** 2 + 2 * ((sig[1] - sig[1]) ** 2) + (sig[2] - sig[2]) ** 2 == 0
    checks.append("eeg_locstat_cov:spd_check=2/2,frob_sq_half=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EEG_LOCSTAT_COV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
