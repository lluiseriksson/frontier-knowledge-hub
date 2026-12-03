"""Exact-Q audit for arXiv:2612.00883 (Dongxu Zhu, Sen Geng, Yuanhao Li, Maohan Li, Cong Jiang et al.):
Single-pixel computational spectroscopy via reconfigurable multimode-fiber encoding:
exact rational verification of Hadamard/multiplexing spectral variance reduction (Fellgett advantage):
measuring a 4-channel spectrum s through an orthogonal +/-1 Hadamard encoding matrix H (H^T H == 4*I)
recovers s = (1/4) * H^T y with per-channel reconstruction variance Var(s_hat_i) == sigma^2 / 4,
strictly 4x lower than direct single-slit scanning variance sigma^2!"""
from fractions import Fraction
import hashlib

def matvec(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]

def main():
    checks = []
    H = [
        [ 1,  1,  1,  1],
        [ 1, -1,  1, -1],
        [ 1,  1, -1, -1],
        [ 1, -1, -1,  1],
    ]
    # Exact H^T H == 4 * I_4 orthogonality:
    for i in range(4):
        for j in range(4):
            dot = sum(H[k][i] * H[k][j] for k in range(4))
            assert dot == (4 if i == j else 0)
    # Exact lossless recovery of arbitrary rational spectrum s:
    s = [Fraction(3, 2), Fraction(7, 4), Fraction(1, 2), Fraction(5, 4)]
    y = matvec(H, s)
    s_rec = [v / 4 for v in matvec(H, y)]
    assert s_rec == s
    # Noise variance reduction: each row of (1/4) H^T has squared L2 norm 4 / 16 == 1/4 < 1!
    for i in range(4):
        var_factor = sum(Fraction(H[k][i] ** 2, 16) for k in range(4))
        assert var_factor == Fraction(1, 4) < Fraction(1)
    checks.append("mmf_singlepix_spec:hadamard_orth=16/16,exact_rec=1/1,fellgett_4x=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MMF_SINGLEPIX_SPEC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
