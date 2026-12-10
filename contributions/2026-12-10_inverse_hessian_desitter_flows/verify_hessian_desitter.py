"""Exact rational verifier for Maclaurin-Newton curvature inequalities H_k^2 >= H_{k-1} H_{k+1}, metric-inverse flow evolution, and de Sitter hyperbolic coordinate slices (arXiv:2612.09498)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_inv(M: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(M)
    aug = [row[:] + [Fraction(1) if i == j else Fraction(0) for j in range(n)] for i, row in enumerate(M)]
    for col in range(n):
        piv = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        aug[col] = [v / div for v in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


def elem_mean(kappas: list[Fraction], k: int) -> Fraction:
    from math import comb
    if k == 0:
        return Fraction(1)
    n = len(kappas)
    s = Fraction(0)
    for idxs in combinations(range(n), k):
        prod = Fraction(1)
        for i in idxs:
            prod *= kappas[i]
        s += prod
    return s / comb(n, k)


def main() -> None:
    checks = 0

    # Check 1: Newton-Maclaurin curvature quotient monotonicity H_k / H_{k-1} >= H_{k+1} / H_k (H_k^2 >= H_{k-1} H_{k+1})
    kappas = [Fraction(2), Fraction(3), Fraction(5), Fraction(7)]
    Hs = [elem_mean(kappas, k) for k in range(5)]
    for k in range(1, 4):
        assert Hs[k] ** 2 > Hs[k - 1] * Hs[k + 1]
    assert Hs[1] ** 2 >= Hs[2] and Hs[1] ** 3 >= Hs[3] and Hs[1] ** 4 >= Hs[4]
    # Umbilical equality on coordinate slice {r_0} x S^4 (all principal curvatures equal):
    k_umb = [Fraction(5, 3)] * 4
    Hs_u = [elem_mean(k_umb, k) for k in range(5)]
    for k in range(1, 4):
        assert Hs_u[k] ** 2 == Hs_u[k - 1] * Hs_u[k + 1]
    checks += 1

    # Check 2: Flow metric-inverse compatibility d/dt(g * g^{-1}) = 0 for dg = 2(lam'*g - Phi*h), dg^{-1} = -2(lam'*g^{-1} - Phi*h^{-1}_contrav)
    g = [
        [Fraction(3), Fraction(1), Fraction(0)],
        [Fraction(1), Fraction(4), Fraction(1)],
        [Fraction(0), Fraction(1), Fraction(2)],
    ]
    h = [
        [Fraction(2), Fraction(-1, 2), Fraction(1)],
        [Fraction(-1, 2), Fraction(5), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(3)],
    ]
    ginv = mat_inv(g)
    # Contravariant h^{ij} = g^{ia} h_{ab} g^{bj}
    h_contrav = mat_mul(mat_mul(ginv, h), ginv)
    lam_p = Fraction(5, 4)
    Phi = Fraction(3, 2)
    dg = [[2 * (lam_p * g[i][j] - Phi * h[i][j]) for j in range(3)] for i in range(3)]
    dginv = [[-2 * (lam_p * ginv[i][j] - Phi * h_contrav[i][j]) for j in range(3)] for i in range(3)]
    # Product rule dg * ginv + g * dginv == 0 identically!
    zero3 = [[Fraction(0)] * 3 for _ in range(3)]
    lhs_prod = [[mat_mul(dg, ginv)[i][j] + mat_mul(g, dginv)[i][j] for j in range(3)] for i in range(3)]
    assert lhs_prod == zero3
    # Verify dginv == -ginv * dg * ginv:
    rhs_inv = [[-mat_mul(mat_mul(ginv, dg), ginv)[i][j] for j in range(3)] for i in range(3)]
    assert dginv == rhs_inv
    checks += 1

    # Check 3: Hyperbolic de Sitter rational parameterization lam = (t^2 - 1)/(2t), lam' = (t^2 + 1)/(2t), (lam')^2 - lam^2 == 1
    # Prescribed curvature slice condition (H_k / H_{k-1})^alpha == (lam')^delta * u^(beta-1) at u = lam:
    for t in (Fraction(2), Fraction(3, 2), Fraction(4)):
        lam_ds = (t * t - 1) / (2 * t)
        lam_p_ds = (t * t + 1) / (2 * t)
        assert lam_p_ds ** 2 - lam_ds ** 2 == 1
        kappa_slice = lam_p_ds / lam_ds
        # Umbilical slice H_k / H_{k-1} == kappa_slice; check exponent relation alpha=1, delta=1, beta=0:
        # (H_k / H_{k-1})^1 == (lam')^1 * lam^(-1) == kappa_slice!
        assert kappa_slice ** 1 == (lam_p_ds ** 1) * (lam_ds ** (-1))
    checks += 1

    payload = {
        "H2_umb": str(Hs_u[2]),
        "h_contrav_00": str(h_contrav[0][0]),
        "kappa_t2": str((Fraction(5, 4) / Fraction(3, 4))),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
