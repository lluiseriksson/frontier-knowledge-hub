"""Exact zero-float verifier for arXiv:2612.11561 (Finite Differences and Total Nonnegativity of Polynomial Translation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations
from math import comb


def det_frac(mat: list[list[Fraction]]) -> Fraction:
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = Fraction(0)
    for col in range(n):
        sub = [[mat[r][c] for c in range(n) if c != col] for r in range(1, n)]
        sign = 1 if (col % 2 == 0) else -1
        total += sign * mat[0][col] * det_frac(sub)
    return total


def forward_diff(seq: list[Fraction], m: int) -> list[Fraction]:
    cur = list(seq)
    for _ in range(m):
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return cur


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Verify Theorem thm:positive-differences (eq:positive-difference) & recovery formula (eq:recover-a):
    coeffs_list = [
        [Fraction(1), Fraction(2), Fraction(0), Fraction(3), Fraction(1)],
        [Fraction(5), Fraction(0), Fraction(7), Fraction(0), Fraction(2), Fraction(1)],
    ]
    for a in coeffs_list:
        n = len(a) - 1
        for s in [Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(3)]:
            # Translated polynomial coefficients b_k(s) = sum_{j=k}^n C(j, k) a_j s^{j-k}
            # Wait: u_k(s) = b_k(s) / C(n, k)
            b = [sum(comb(j, k) * a[j] * (s ** (j - k)) for j in range(k, n + 1)) for k in range(n + 1)]
            # Wait: check normalization in Theorem 1: u_k(s) = sum_{j=k}^n C(n-k, j-k) a_j s^j / C(n,j)
            # Notice C(j, k) / C(n, k) = C(n-k, j-k) / C(n, j)! Check b_k(s) * s^k / C(n,k) == u_k(s)!
            u = [sum(comb(n - k, j - k) * a[j] * (s ** j) / comb(n, j) for j in range(k, n + 1)) for k in range(n + 1)]
            for k in range(n + 1):
                assert u[k] == b[k] * (s ** k) / comb(n, k)
                checks += 1

            # Verify (-1)^m Delta^m u_k(s) = sum_{j=k}^{n-m} (a_j s^j / C(n,j)) * C(n-k-m, j-k) >= 0
            for m in range(n + 1):
                dm = forward_diff(u, m)
                for k in range(n - m + 1):
                    lhs = ((-1) ** m) * dm[k]
                    rhs = sum(a[j] * (s ** j) * comb(n - k - m, j - k) / comb(n, j) for j in range(k, n - m + 1))
                    assert lhs == rhs
                    assert lhs >= 0
                    checks += 1

            # Verify recovery formula (eq:recover-a) & Lemma lem:upper-inversion:
            xi = [((-1) ** (n - k)) * forward_diff(u, n - k)[k] for k in range(n + 1)]
            for k in range(n + 1):
                recovered_ak = Fraction(comb(n, k)) * xi[k] / (s ** k)
                assert recovered_ak == a[k]
                assert u[k] == sum(comb(n - k, j - k) * xi[j] for j in range(k, n + 1))
                checks += 1

    results["finite_diff_and_inversion_verified"] = True

    # 2. Verify Theorem prop:sharp: b_k(s) >= s^{l-k} (C(n,k)/C(n,l)) b_l(s) and sharp threshold:
    a_test = [Fraction(2), Fraction(1), Fraction(4), Fraction(3), Fraction(5)]
    n = len(a_test) - 1
    for s in [Fraction(1, 3), Fraction(1), Fraction(4)]:
        b = [sum(comb(j, k) * a_test[j] * (s ** (j - k)) for j in range(k, n + 1)) for k in range(n + 1)]
        for k in range(n + 1):
            for l in range(k + 1, n + 1):
                lhs = b[k]
                rhs = (s ** (l - k)) * Fraction(comb(n, k), comb(n, l)) * b[l]
                assert lhs >= rhs
                # Check strict inequality when any a_j > 0 for k <= j < n
                if any(a_test[j] > 0 for j in range(k, n)):
                    assert lhs > rhs
                # Check sharp condition (eq:sharp-condition) on boundary polynomial f(x) = x^n (only a_n = 1):
                rhs_bn = Fraction(comb(n, k)) * (s ** (n - k))
                rhs_bl = Fraction(comb(n, l)) * (s ** (n - l))
                assert (rhs_bn >= rhs_bl) == (s ** (l - k) >= Fraction(comb(n, l), comb(n, k)))
                checks += 1

    # 3. Verify Theorem thm:TN (exact minor positivity criterion of translation matrix U):
    # f(x) = 2 + 3 x^2 + 5 x^4 (n = 4, positive support S = {0, 2, 4}, r = 3):
    a_sparse = [Fraction(2), Fraction(0), Fraction(3), Fraction(0), Fraction(5)]
    n = 4
    S = [0, 2, 4]
    r = len(S)
    t_vals = [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)]  # 0 < t_1 < t_2 < t_3 < t_4
    m = len(t_vals)
    # Build U[i, j] = u_i(t_j) for 0 <= i <= n (5 rows), 0 <= j < m (4 cols)
    U = [
        [sum(comb(n - i, q - i) * a_sparse[q] * (t_vals[j] ** q) / comb(n, q) for q in range(i, n + 1)) for j in range(m)]
        for i in range(n + 1)
    ]
    pos_minors = 0
    zero_minors = 0
    for p in range(1, min(n + 1, m) + 1):
        for rows in combinations(range(n + 1), p):
            for cols in combinations(range(m), p):
                sub = [[U[ri][cj] for cj in cols] for ri in rows]
                d = det_frac(sub)
                assert d >= 0
                if p > r:
                    assert d == 0
                    zero_minors += 1
                else:
                    cond = all(rows[a_idx] <= S[r - p + a_idx] for a_idx in range(p))
                    assert (d > 0) == cond
                    if d > 0:
                        pos_minors += 1
                    else:
                        zero_minors += 1
                checks += 1
    results["tn_pos_minors"] = pos_minors
    results["tn_zero_minors"] = zero_minors

    # 4. Verify binomial translation example f(x) = (1+x)^n => (-1)^m Delta^m u_k(s) = s^k (1+s)^{n-k-m}:
    for n_ex in [3, 5]:
        s = Fraction(2, 3)
        u_ex = [(s ** k) * ((1 + s) ** (n_ex - k)) for k in range(n_ex + 1)]
        for m_ex in range(n_ex + 1):
            dm = forward_diff(u_ex, m_ex)
            for k in range(n_ex - m_ex + 1):
                assert ((-1) ** m_ex) * dm[k] == (s ** k) * ((1 + s) ** (n_ex - k - m_ex))
                checks += 1

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
