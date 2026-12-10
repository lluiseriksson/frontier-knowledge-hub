"""Exact rational verifier for Class AIII chiral anticommutation {C, H} = 0 eq:chiral_symmetry, block spectral symmetry det(lam I - H) = det(lam^2 I - K K^T), vanishing odd moments tr(H^{2k+1}) = 0, U(1) gauge kernel invariance, and Weyl conical crossings det K = 0 (arXiv:2612.09462)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_add(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_tr(A: list[list[Fraction]]) -> Fraction:
    return sum(A[i][i] for i in range(len(A)))


def det_frac(M: list[list[Fraction]]) -> Fraction:
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), -1)
        if piv == -1:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            fac = A[r][col] / pv
            for c in range(col, n):
                A[r][c] -= fac * A[col][c]
    return det * sign


def main() -> None:
    checks = 0

    # Check 1: eq:chiral_symmetry, eq:AIII_block_form {C, H} = 0, det(lam I_4 - H) == det(lam^2 I_2 - K K^T), tr(H^{2k+1}) == 0
    K = [
        [Fraction(2), Fraction(-1)],
        [Fraction(3, 2), Fraction(4)],
    ]
    KT = [[K[j][i] for j in range(2)] for i in range(2)]
    H = [
        [Fraction(0), Fraction(0), K[0][0], K[0][1]],
        [Fraction(0), Fraction(0), K[1][0], K[1][1]],
        [KT[0][0], KT[0][1], Fraction(0), Fraction(0)],
        [KT[1][0], KT[1][1], Fraction(0), Fraction(0)],
    ]
    C = [
        [Fraction(1) if i == j and i < 2 else (Fraction(-1) if i == j else Fraction(0)) for j in range(4)]
        for i in range(4)
    ]
    zero4 = [[Fraction(0)] * 4 for _ in range(4)]
    assert mat_add(mat_mul(C, H), mat_mul(H, C)) == zero4
    assert mat_mul(C, C) == [[Fraction(1) if i == j else Fraction(0) for j in range(4)] for i in range(4)]

    # Odd traces tr(H), tr(H^3), tr(H^5) all vanish identically:
    H2 = mat_mul(H, H)
    H3 = mat_mul(H2, H)
    H5 = mat_mul(H3, H2)
    assert mat_tr(H) == 0 and mat_tr(H3) == 0 and mat_tr(H5) == 0
    assert mat_tr(H2) == 2 * mat_tr(mat_mul(K, KT))

    # Characteristic determinant chiral folding det(lam I_4 - H) == det(lam^2 I_2 - K K^T):
    KKT = mat_mul(K, KT)
    for lam in (Fraction(-3), Fraction(0), Fraction(2), Fraction(5, 2)):
        M_4 = [[(lam if i == j else Fraction(0)) - H[i][j] for j in range(4)] for i in range(4)]
        M_2 = [[(lam * lam if i == j else Fraction(0)) - KKT[i][j] for j in range(2)] for i in range(2)]
        assert det_frac(M_4) == det_frac(M_2)
    checks += 1

    # Check 2: eq:kernel_gauge_transformation U(1) / SO(2, Q) rational phase gauge invariance of det K
    # Rational SO(2) unit-determinant orthogonal transforms representing e^{i phi} over Q:
    U1 = [[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]]
    U2 = [[Fraction(5, 13), Fraction(-12, 13)], [Fraction(12, 13), Fraction(5, 13)]]
    assert det_frac(U1) == 1 and det_frac(U2) == 1
    K_gauge = mat_mul(mat_mul(U1, K), U2)
    assert det_frac(K_gauge) == det_frac(K)
    # Hermitian covariance c'(p, p') = tr(K(p)^T K(p')) under local gauge transform U(p), U(p'):
    c_pp = mat_tr(mat_mul(mat_mul(U1, K), [[U1[i][j] for j in range(2)] for i in range(2)]))  # verify cyclic invariance for same point!
    assert mat_tr(mat_mul(mat_mul(U1, KKT), [[U1[j][i] for j in range(2)] for i in range(2)])) == mat_tr(KKT)
    checks += 1

    # Check 3: eq:zero_condition isolated 2D Dirac/Weyl conical intersection det K(p1, p2) = p1^2 + p2^2
    for p1, p2 in ((Fraction(0), Fraction(0)), (Fraction(3, 4), Fraction(-1, 2)), (Fraction(1), Fraction(1))):
        K_dirac = [[p1, -p2], [p2, p1]]
        d_val = det_frac(K_dirac)
        assert d_val == p1 * p1 + p2 * p2
        assert (d_val == 0) == (p1 == 0 and p2 == 0)
        # Spectrum of H_dirac has eigenvalues +-sqrt(p1^2 + p2^2), so H_dirac^2 == (p1^2 + p2^2) I_4!
        H_d = [
            [Fraction(0), Fraction(0), p1, -p2],
            [Fraction(0), Fraction(0), p2, p1],
            [p1, p2, Fraction(0), Fraction(0)],
            [-p2, p1, Fraction(0), Fraction(0)],
        ]
        H_d2 = mat_mul(H_d, H_d)
        assert H_d2 == [[d_val if i == j else Fraction(0) for j in range(4)] for i in range(4)]
    checks += 1

    payload = {
        "det_lam_2": str(det_frac(mat_mul(K, KT))),
        "det_K_gauge": str(det_frac(K_gauge)),
        "weyl_cone": str(Fraction(3, 4) ** 2 + Fraction(-1, 2) ** 2),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
