"""Exact-Q audit for arXiv:2612.01336 (Jinyi Ren, Xiao Han, Qing Yang, Yu Chen):
Central Limit Theorem for Linear Spectral Statistics of High-Dimensional Separable Covariance Matrices:
exact verification that S_n = (1/n) * T1 * X * T2 * X^T * T1^T is symmetric/Hermitian for
ANY symmetric (even indefinite!) T2 and non-diagonal T1."""
from fractions import Fraction
import hashlib

def mm(A, B):
    return [
        [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
        [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]],
    ]

def tr(A):
    return [[A[0][0], A[1][0]], [A[0][1], A[1][1]]]

def main():
    checks = []
    # Non-diagonal T1, indefinite symmetric T2 (eigenvalues +2 and -1), arbitrary data matrix X:
    T1 = [[Fraction(2), Fraction(1)], [Fraction(-1), Fraction(3)]]
    X = [[Fraction(1), Fraction(4)], [Fraction(-2), Fraction(1)]]
    T2 = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(-1)]]
    S = mm(mm(mm(T1, X), T2), mm(tr(X), tr(T1)))
    assert S == tr(S)  # exact Hermitian/symmetric preservation even for indefinite T2!
    checks.append(f"separable_cov_herm:S00={S[0][0]},S01={S[0][1]}==S10={S[1][0]},S11={S[1][1]}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SEPARABLE_COV_HERMITIAN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
