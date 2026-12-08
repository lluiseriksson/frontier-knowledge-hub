#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.11162 (Coupled Multidisciplinary Surrogates)."""

from fractions import Fraction
import hashlib


def l1_norm(vec):
    return sum(-v if v < 0 else v for v in vec)


def solve_lin(A, b):
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        piv = M[c][c]
        assert piv != 0
        for r in range(c + 1, n):
            fac = M[r][c] / piv
            for j in range(c, n + 1):
                M[r][j] -= fac * M[c][j]
    x = [Fraction(0)] * n
    for i in range(n - 1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x


def check_coupled_fpi_and_residuals():
    checks = 0
    # 3-discipline linear/affine contractive coupling y = B*y + g(x), ||B||_1 <= L < 1
    B = [
        [Fraction(0), Fraction(1, 4), Fraction(1, 5)],
        [Fraction(1, 3), Fraction(0), Fraction(1, 6)],
        [Fraction(1, 5), Fraction(1, 4), Fraction(0)],
    ]
    # Max column sum = max(1/3+1/5=8/15, 1/4+1/4=1/2, 1/5+1/6=11/30) = 8/15 < 1
    col_sums = [sum(B[r][c] for r in range(3)) for c in range(3)]
    L = max(col_sums)
    assert L == Fraction(8, 15) < 1
    checks += 1

    designs = [
        [Fraction(1), Fraction(2), Fraction(-1)],
        [Fraction(-3, 2), Fraction(1, 2), Fraction(4)],
    ]
    for g in designs:
        I_minus_B = [[Fraction(1 if i == j else 0) - B[i][j] for j in range(3)] for i in range(3)]
        y_star = solve_lin(I_minus_B, g)
        # Residual r(y) = y - (B*y + g) is identically zero at equilibrium y_star
        res_star = [y_star[i] - (sum(B[i][j] * y_star[j] for j in range(3)) + g[i]) for i in range(3)]
        assert res_star == [Fraction(0)] * 3
        checks += 1

        # Exact rational FPI trajectory from y^(0) = [0,0,0]
        y = [Fraction(0), Fraction(0), Fraction(0)]
        step_prev = None
        for k in range(1, 10):
            y_next = [sum(B[i][j] * y[j] for j in range(3)) + g[i] for i in range(3)]
            res_y = [y[i] - y_next[i] for i in range(3)]
            err_cur = l1_norm([y_next[i] - y_star[i] for i in range(3)])
            err_prev = l1_norm([y[i] - y_star[i] for i in range(3)])
            # Exact contraction bound ||y_{k} - y*||_1 <= L * ||y_{k-1} - y*||_1
            assert err_cur <= L * err_prev
            # Residual vs equilibrium error relation (1-L)*||y-y*||_1 <= ||r(y)||_1 <= (1+L)*||y-y*||_1
            r_norm = l1_norm(res_y)
            assert (1 - L) * err_prev <= r_norm <= (1 + L) * err_prev
            if step_prev is not None:
                assert r_norm <= L * step_prev
            step_prev = r_norm
            y = y_next
            checks += 2
    return checks


def main():
    total = check_coupled_fpi_and_residuals()
    payload = f"2612.11162|total={total}".encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
