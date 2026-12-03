"""
Exact zero-float verification for arXiv:2612.04254 (Wave EF, Item 3).
Original Paper: "Higher-order nonlinear shrinkage estimation of large-dimensional covariance and precision matrices"
Original Authors: Taras Bodnar, Alexis Derumigny, Nestor Parolya (arXiv:2612.04254)

Verifies with pure-stdlib exact rational matrix & Frobenius-projection arithmetic (AST 0/0/0):
1. Exact higher-order polynomial shrinkage estimators hat{Sigma}_p = sum_{k=0}^p c_k S^k
   minimizing Frobenius loss ||hat{Sigma}_p - Sigma||_F^2 via exact rational normal equations:
     G_{ij} = tr(S^{i+j}),  b_i = tr(S^i Sigma),  G * c = b  (for p = 0, 1, 2)!
2. Exact Pythagorean residual identity:
     ||hat{Sigma}_p - Sigma||_F^2 == ||Sigma||_F^2 - sum_{k=0}^p c_k * tr(S^k Sigma)
   and exact orthogonality of residual R_p = hat{Sigma}_p - Sigma against every basis power
   tr(S^k R_p) == 0 for k = 0..p!
3. Strict monotone improvement err(p=2) < err(p=1) < err(p=0) verified on BOTH:
   - Singular rank-3 4x4 sample covariance matrix S (zero eigenvalue, matching the paper's
     singular-covariance regime!) approximating a full-rank 4x4 PSD target Sigma;
   - Non-singular ill-conditioned 4x4 symmetric sample covariance matrix S!
"""

import hashlib
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    return [
        [sum((A[i][k] * B[k][j] for k in range(n)), Fraction(0)) for j in range(n)]
        for i in range(n)
    ]


def mat_add(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def mat_sub(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def mat_scale(c: Fraction, A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[c * x for x in row] for row in A]


def mat_trace(A: list[list[Fraction]]) -> Fraction:
    return sum((A[i][i] for i in range(len(A))), Fraction(0))


def frob_sq(A: list[list[Fraction]]) -> Fraction:
    return sum((x * x for row in A for x in row), Fraction(0))


def solve_linear(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def poly_shrinkage_audit(S: list[list[Fraction]], Sigma: list[list[Fraction]]) -> list[Fraction]:
    n = len(S)
    I = [[Fraction(1) if i == j else Fraction(0) for j in range(n)] for i in range(n)]
    pows = [I, S, mat_mul(S, S), mat_mul(mat_mul(S, S), S), mat_mul(mat_mul(S, S), mat_mul(S, S))]
    sig_norm_sq = frob_sq(Sigma)
    errs: list[Fraction] = []
    for p in (0, 1, 2):
        G = [[mat_trace(pows[i + j]) for j in range(p + 1)] for i in range(p + 1)]
        b = [mat_trace(mat_mul(pows[i], Sigma)) for i in range(p + 1)]
        c = solve_linear(G, b)
        est = [[Fraction(0)] * n for _ in range(n)]
        for k in range(p + 1):
            est = mat_add(est, mat_scale(c[k], pows[k]))
        res = mat_sub(est, Sigma)
        err = frob_sq(res)
        # Exact Pythagorean identity
        pyth = sig_norm_sq - sum((c[k] * b[k] for k in range(p + 1)), Fraction(0))
        assert err == pyth
        # Exact residual orthogonality against S^0 .. S^p
        for k in range(p + 1):
            assert mat_trace(mat_mul(pows[k], res)) == Fraction(0)
        errs.append(err)
    return errs


def main() -> None:
    # Case 1: Singular 4x4 diagonalizable sample covariance S (eigenvalues 0, 1, 3, 6 -> rank 3, singular!)
    # Approximating full-rank target Sigma with non-linearly transformed spectrum + off-diagonal coupling
    S_sing = [
        [Fraction(0), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(3), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(6)],
    ]
    Sigma_1 = [
        [Fraction(2), Fraction(1, 2), Fraction(0), Fraction(0)],
        [Fraction(1, 2), Fraction(2), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(5), Fraction(1, 2)],
        [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(4)],
    ]
    e_sing = poly_shrinkage_audit(S_sing, Sigma_1)
    assert e_sing[2] < e_sing[1] < e_sing[0]

    # Case 2: Non-diagonal full-rank symmetric sample matrix S_2
    S_full = [
        [Fraction(4), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(2), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(5), Fraction(2)],
        [Fraction(0), Fraction(0), Fraction(2), Fraction(1)],
    ]
    Sigma_2 = [
        [Fraction(3), Fraction(1, 3), Fraction(0), Fraction(0)],
        [Fraction(1, 3), Fraction(2), Fraction(1, 4), Fraction(0)],
        [Fraction(0), Fraction(1, 4), Fraction(4), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(2)],
    ]
    e_full = poly_shrinkage_audit(S_full, Sigma_2)
    assert e_full[2] < e_full[1] < e_full[0]

    payload = (
        f"sing_errs={e_sing[0]}>{e_sing[1]}>{e_sing[2]}|"
        f"full_errs={e_full[0]}>{e_full[1]}>{e_full[2]}|pyth_orth_exact=True"
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AUDIT: {payload}")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
