"""Exact zero-float verifier for arXiv:2612.11480 (Counting D_4 quartic polynomials)."""
from __future__ import annotations

import hashlib
import json


def det3(m: list[list[int]]) -> int:
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def eval_resolvent_4a(a: int, b: int, c: int, d: int, e: int, x: int) -> tuple[int, int]:
    """Compute both sides of eq:Desnanot-Jacobi with y = c - x:
    LHS = (x^2 - 4*a*e)*(b^2 - 4*a*y) - (x*b - 2*a*d)^2
    RHS = 2 * a * det([[2a, b, x], [b, 2y, d], [x, d, 2e]])."""
    y = c - x
    lhs = (x * x - 4 * a * e) * (b * b - 4 * a * y) - (x * b - 2 * a * d) ** 2
    mat = [[2 * a, b, x], [b, 2 * y, d], [x, d, 2 * e]]
    rhs = 2 * a * det3(mat)
    return lhs, rhs


def quartic_from_roots(a: int, r: list[int]) -> list[int]:
    """Return [a, b, c, d, e] of a * prod (X - r_i)."""
    # Expand prod (X - r_i):
    coeffs = [1]
    for root in r:
        nxt = [0] * (len(coeffs) + 1)
        for i, ci in enumerate(coeffs):
            nxt[i] += ci
            nxt[i + 1] -= ci * root
        coeffs = nxt
    return [a * ci for ci in coeffs]


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Verify exact Desnanot-Jacobi identity eq:Desnanot-Jacobi across arbitrary integer quartics & x values:
    for a, b, c, d, e in [(1, 0, 5, 0, 4), (2, -3, 7, 1, -5), (-1, 4, -2, 3, 6)]:
        for x in range(-5, 8):
            lhs, rhs = eval_resolvent_4a(a, b, c, d, e, x)
            assert lhs == rhs
            checks += 1
    results["desnanot_jacobi_identity_exact"] = True

    # 2. Verify Example rem:problems: f = (X^2 + 1)(X^2 + 4) = X^4 + 5 X^2 + 4
    # gives TWO distinct decomposable ternary forms F_1 (x=-4, y=9) and F_2 (x=5, y=0) with zero determinant:
    a, b, c, d, e = 1, 0, 5, 0, 4
    for x_root, y_val in [(-4, 9), (5, 0)]:
        lhs, rhs = eval_resolvent_4a(a, b, c, d, e, x_root)
        assert lhs == 0 and rhs == 0
        # Verify F(X^2, X, 1) == a X^4 + b X^3 + (x+y) X^2 + d X + e:
        assert x_root + y_val == c
        checks += 1

    # 3. Verify Proposition prop:fF on split integer quartic a * prod_{i=1}^4 (X - alpha_i):
    # Resolvent roots beta_1 = alpha_1*alpha_2 + alpha_3*alpha_4, beta_2 = alpha_1*alpha_3 + alpha_2*alpha_4, beta_3 = alpha_1*alpha_4 + alpha_2*alpha_3
    # give THREE distinct decomposable ternary forms F_1, F_2, F_3 with vanishing Gram determinant!
    for a in [1, 2]:
        roots = [1, 2, -1, 3]
        coeffs = quartic_from_roots(a, roots)
        qa, qb, qc, qd, qe = coeffs
        betas = [
            a * (roots[0] * roots[1] + roots[2] * roots[3]),
            a * (roots[0] * roots[2] + roots[1] * roots[3]),
            a * (roots[0] * roots[3] + roots[1] * roots[2]),
        ]
        assert len(set(betas)) == 3
        for x_b in betas:
            lhs, rhs = eval_resolvent_4a(qa, qb, qc, qd, qe, x_b)
            assert lhs == 0 and rhs == 0
            checks += 1
    results["split_quartic_3_resolvent_forms_verified"] = True

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
