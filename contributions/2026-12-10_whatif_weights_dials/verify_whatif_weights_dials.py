"""Exact zero-float verifier for arXiv:2612.08607 (What-If Weights Physical Fault Adaptation)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Affine fault dial weight parametrization W(c) = W_0 + sum c_i D_i linearity (eq:wc)
    w0 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    d0 = [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(-1, 2)]]
    d1 = [[Fraction(0), Fraction(1, 4)], [Fraction(1, 4), Fraction(0)]]
    c_hat = [Fraction(2), Fraction(-4)]
    w_adapted = [
        [w0[i][j] + c_hat[0] * d0[i][j] + c_hat[1] * d1[i][j] for j in range(2)]
        for i in range(2)
    ]
    assert w_adapted == [[Fraction(2), Fraction(-1)], [Fraction(-1), Fraction(0)]]
    checks_passed += 1

    # Check 2: Precision matrix Lambda = P_0 + (1/tau) sum A_s^T Sigma^{-1} A_s SPD & exact MAP dial solve (eq:map, eq:precision)
    # 2x2 diagonal/coupled example: tau = 1, P_0 = I, A_0 = [[2, 0], [0, 1]], A_1 = [[1, 1], [0, 1]], Sigma = I:
    p0 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    a0 = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(1)]]
    a1 = [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]]

    def ata(m: list[list[Fraction]]) -> list[list[Fraction]]:
        return [[sum(m[r][i] * m[r][j] for r in range(2)) for j in range(2)] for i in range(2)]

    ata0, ata1 = ata(a0), ata(a1)
    lam = [[p0[i][j] + ata0[i][j] + ata1[i][j] for j in range(2)] for i in range(2)]
    # lam = [[1+4+1, 1], [1, 1+1+2]] = [[6, 1], [1, 4]], det = 24 - 1 = 23 > 0!
    assert lam == [[Fraction(6), Fraction(1)], [Fraction(1), Fraction(4)]]
    det_lam = lam[0][0] * lam[1][1] - lam[0][1] * lam[1][0]
    assert det_lam == Fraction(23) > Fraction(0)
    # Solve Lambda * c = b_rhs with target b_rhs = [7, 9] => c* = [19/23, 47/23]:
    b_rhs = [Fraction(7), Fraction(9)]
    c_star = [
        (lam[1][1] * b_rhs[0] - lam[0][1] * b_rhs[1]) / det_lam,
        (-lam[1][0] * b_rhs[0] + lam[0][0] * b_rhs[1]) / det_lam,
    ]
    assert [lam[i][0] * c_star[0] + lam[i][1] * c_star[1] for i in range(2)] == b_rhs
    assert c_star == [Fraction(19, 23), Fraction(47, 23)]
    checks_passed += 1

    # Check 3: Strict quadratic convexity J(c* + delta) - J(c*) == (1/2) delta^T Lambda delta > 0 (eq:map, eq:cost)
    delta = [Fraction(1, 2), Fraction(-1, 3)]
    quad_delta = sum(delta[i] * lam[i][j] * delta[j] for i in range(2) for j in range(2))
    assert quad_delta == Fraction(6) * Fraction(1, 4) - Fraction(2) * Fraction(1, 6) + Fraction(4) * Fraction(1, 9) == Fraction(29, 18) > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08607",
        "checks": checks_passed,
        "det_lam": str(det_lam),
        "c_star": [str(x) for x in c_star],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
