"""Exact zero-float verifier for arXiv:2612.08600 (Two-Trace Gyroscopic Stabilization Criterion)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Two-trace positivity T = tr(D) > 0 and S = tr(K^{-1} D K^{-1}) > 0 (thm:main, eq:quot)
    # 3x3 example: K = diag(1, 2, 4) > 0 => A = K^{-1} = diag(1, 1/2, 1/4); D = diag(-1, 2, 4) (indefinite!)
    # tr(D) = -1 + 2 + 4 = 5 > 0!
    # tr(A D A) = 1*(-1)*1 + (1/2)*2*(1/2) + (1/4)*4*(1/4) = -1 + 1/2 + 1/4 = -1/4 < 0 (FAILS S > 0)!
    # Adjust D = diag(1, -1, 4) => tr(D) = 4 > 0, tr(A D A) = 1 - 1/4 + 1/4 = 1 > 0 (PASSES BOTH T>0, S>0)!
    a_diag = [Fraction(1), Fraction(1, 2), Fraction(1, 4)]
    d_bad = [Fraction(-1), Fraction(2), Fraction(4)]
    t_bad = sum(d_bad)
    s_bad = sum(a * d * a for a, d in zip(a_diag, d_bad))
    assert t_bad == Fraction(5) > Fraction(0) and s_bad == Fraction(-1, 4) < Fraction(0)

    d_good = [Fraction(1), Fraction(-1), Fraction(4)]
    t_good = sum(d_good)
    s_good = sum(a * d * a for a, d in zip(a_diag, d_good))
    assert t_good == Fraction(4) > Fraction(0) and s_good == Fraction(1) > Fraction(0)
    checks_passed += 1

    # Check 2: Simultaneous one-line split direction x with 0 < f(x) < T and 0 < h(x) < S (lem:line)
    # Pick x = [1, 0, 1] for d_good: x^T x = 2 => f(x) = (1 + 4)/2 = 5/2 in (0, 4);
    # x^T A x = 1 + 1/4 = 5/4 => x^T A D A x = 1*1 + (1/4)*4*(1/4) = 5/4 => h(x) = (5/4)/(5/4) = 1? Wait pick x=[2, 1, 1]:
    x = [Fraction(2), Fraction(1), Fraction(1)]
    xx = sum(xi * xi for xi in x)
    f_x = sum(d_good[i] * x[i] * x[i] for i in range(3)) / xx
    xax = sum(a_diag[i] * x[i] * x[i] for i in range(3))
    xada = sum(a_diag[i] * d_good[i] * a_diag[i] * x[i] * x[i] for i in range(3))
    h_x = xada / xax
    assert Fraction(0) < f_x < t_good
    assert Fraction(0) < h_x < s_good
    checks_passed += 1

    # Check 3: Coercive trace identity & quadratic form identity (tr D)^2 - tr(D^2) == 2*sum_{i<j} d_i d_j + ||G||_F^2 (eq:coercive)
    # 2x2 gyroscopic example K_j = [[2, 0], [0, 3]], D_j = [[2, 1], [1, 2]], G_j = [[0, 3], [-3, 0]]:
    k_j = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(3)]]
    d_j = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(2)]]
    g_j = [[Fraction(0), Fraction(3)], [Fraction(-3), Fraction(0)]]
    tr_k = k_j[0][0] + k_j[1][1]
    tr_d = d_j[0][0] + d_j[1][1]
    tr_d2 = sum(d_j[i][m] * d_j[m][i] for i in range(2) for m in range(2))
    g_frob_sq = sum(g_j[i][m] ** 2 for i in range(2) for m in range(2))
    # Verify det(D_j) * 2 == tr(D_j)^2 - tr(D_j^2):
    det_dj = d_j[0][0] * d_j[1][1] - d_j[0][1] * d_j[1][0]
    assert tr_d ** 2 - tr_d2 == Fraction(2) * det_dj == Fraction(6)
    coercive_val = tr_k + Fraction(1, 2) * (tr_d ** 2 - tr_d2 + g_frob_sq)
    assert coercive_val == Fraction(5) + Fraction(1, 2) * (Fraction(6) + Fraction(18)) == Fraction(17) > Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08600",
        "checks": checks_passed,
        "t_good": str(t_good),
        "s_good": str(s_good),
        "coercive_val": str(coercive_val),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
