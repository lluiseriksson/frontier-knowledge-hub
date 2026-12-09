"""Exact-Q verifier for arXiv:2612.10769 (Householder Orthogonality & MLSVD Bounds)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10769"
TITLE = "Efficient tensor compression and optimization for the canonical polyadic decomposition"


def householder_apply(v: list[Fraction], x: list[Fraction]) -> list[Fraction]:
    # H = I - 2 * v v^T / ||v||^2
    vv = sum(vi * vi for vi in v)
    vx = sum(vi * xi for vi, xi in zip(v, x))
    coeff = (Fraction(2) * vx) / vv
    return [xi - coeff * vi for xi, vi in zip(x, v)]


def check_householder_symmetry_involution_isometry() -> dict:
    v = [Fraction(3, 2), Fraction(-1, 4), Fraction(2, 3)]
    x = [Fraction(5, 3), Fraction(1, 2), Fraction(-3, 4)]
    y = [Fraction(-1, 5), Fraction(4, 7), Fraction(2, 1)]
    hx = householder_apply(v, x)
    hy = householder_apply(v, y)
    hhx = householder_apply(v, hx)
    # Involution H^2 x = x
    assert hhx == x
    # Isometry ||H x||^2 = ||x||^2
    assert sum(a * a for a in hx) == sum(a * a for a in x)
    # Symmetry <Hx, y> = <x, Hy>
    assert sum(a * b for a, b in zip(hx, y)) == sum(a * b for a, b in zip(x, hy))
    return {"name": "householder_symmetry_involution_isometry", "norm_sq": str(sum(a * a for a in hx)), "pass": True}


def check_svd_components_clamping() -> dict:
    # Eq. (eq:svd-components): P_l = min(I_l, max(1, k_l)) in [1, I_l] for I_l >= 1
    results = []
    for i_l, k_l in [(10, -2), (10, 1), (10, 6), (10, 15), (1, 5)]:
        p_l = min(i_l, max(1, k_l))
        assert 1 <= p_l <= i_l
        results.append(p_l)
    assert results == [1, 1, 6, 10, 1]
    return {"name": "svd_components_clamping", "clamped": results, "pass": True}


def check_gram_symmetric_matrix_psd() -> dict:
    # B = Q^T G Q symmetric and x^T B x = (Qx)^T G (Qx) >= 0 for G = diag(2, 3)
    g_diag = [Fraction(2), Fraction(3)]
    q = [[Fraction(1, 2), Fraction(-1, 3)], [Fraction(3, 5), Fraction(2, 5)]]
    x = [Fraction(3, 4), Fraction(-1, 2)]
    qx = [q[0][0] * x[0] + q[0][1] * x[1], q[1][0] * x[0] + q[1][1] * x[1]]
    quad = sum(g_diag[i] * qx[i] * qx[i] for i in range(2))
    assert quad >= 0
    return {"name": "gram_symmetric_matrix_psd", "quad": str(quad), "pass": True}


def main() -> None:
    checks = [
        check_householder_symmetry_involution_isometry(),
        check_svd_components_clamping(),
        check_gram_symmetric_matrix_psd(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
