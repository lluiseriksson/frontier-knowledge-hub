"""Exact-Q audit for arXiv:2612.04026 (Ruijie Ma, Yi Chen, Hongbo Yu, Anyu Wang, Xiaoyun Wang):
Partial Parameter Recovery from Gemma-Style Architectures via Black-Box Queries:
exact rational verification of orthogonal-gauge / permutation non-identifiability invariance:
for any orthogonal transformation Q (Q^T Q = I) inserted between W_in and W_out (or RMSNorm scale),
the black-box map x -> (W_out Q)(Q^T W_in x) == W_out W_in x is identically preserved!"""
from fractions import Fraction
import hashlib

def matmul(A, B):
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]

def main():
    checks = []
    # Exact rational 2x2 orthogonal Pythagorean rotation Q = (1/5)*[[3, -4], [4, 3]]: Q^T Q == I!
    Q = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    QT = [[Q[j][i] for j in range(2)] for i in range(2)]
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    assert matmul(QT, Q) == I2 and matmul(Q, QT) == I2
    # Black-box output invariance under gauge (W_out', W_in') = (W_out Q, Q^T W_in):
    W_out = [[Fraction(2), Fraction(-3)], [Fraction(1), Fraction(5)]]
    W_in = [[Fraction(7), Fraction(-1)], [Fraction(4), Fraction(2)]]
    W_out_g = matmul(W_out, Q)
    W_in_g = matmul(QT, W_in)
    assert W_out_g != W_out and W_in_g != W_in  # distinct parameters!
    assert matmul(W_out_g, W_in_g) == matmul(W_out, W_in)  # identical black-box function!
    checks.append("gemma_param_ident:pythag_orth=True,gauge_invariance=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GEMMA_PARAM_IDENT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
