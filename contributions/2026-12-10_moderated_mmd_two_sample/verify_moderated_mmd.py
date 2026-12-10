"""Exact rational verifier for Nystrom moderated RKHS kernel matrices K_A = (K + lam I)^{-1} K, unbiased U-stat vs biased V-stat M3D eq:expr:M3D, and permutation p-value rejection equivalence lem:rej_rule_equi (arXiv:2612.09468)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_add(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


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


def quad(M: list[list[Fraction]], v: list[Fraction]) -> Fraction:
    return sum(v[i] * M[i][j] * v[j] for i in range(len(v)) for j in range(len(v)))


def main() -> None:
    checks = 0

    # Check 1: eq:exact_exp_KA resolvent identity & SPD moderated kernel K_lam = (K + lam I)^{-1} K
    K = [
        [Fraction(3), Fraction(1), Fraction(0)],
        [Fraction(1), Fraction(4), Fraction(1)],
        [Fraction(0), Fraction(1), Fraction(2)],
    ]
    lam = Fraction(2)
    I3 = [[Fraction(1) if i == j else Fraction(0) for j in range(3)] for i in range(3)]
    K_plus_lam = mat_add(K, [[lam * I3[i][j] for j in range(3)] for i in range(3)])
    R_inv = mat_inv(K_plus_lam)
    K_mod = mat_mul(R_inv, K)
    # Exact resolvent identity (K + lam I)^{-1} K == I - lam * (K + lam I)^{-1}
    rhs_res = [[I3[i][j] - lam * R_inv[i][j] for j in range(3)] for i in range(3)]
    assert K_mod == rhs_res

    mu_diff = [Fraction(1, 2), Fraction(-1, 3), Fraction(-1, 6)]
    assert sum(mu_diff) == 0
    eta2_sq = quad(K_mod, mu_diff)
    assert eta2_sq > 0
    checks += 1

    # Check 2: expr:M3D two-sample unbiased U-statistic vs biased V-statistic on Q^3 features
    X_feats = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(1)],
    ]
    Y_feats = [
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(1)],
    ]
    n_x, n_y = len(X_feats), len(Y_feats)

    def kA(u: list[Fraction], v: list[Fraction]) -> Fraction:
        return sum(u[i] * K_mod[i][j] * v[j] for i in range(3) for j in range(3))

    term_xx = sum(kA(X_feats[i], X_feats[j]) for i in range(n_x) for j in range(n_x) if i != j) / (n_x * (n_x - 1))
    term_yy = sum(kA(Y_feats[i], Y_feats[j]) for i in range(n_y) for j in range(n_y) if i != j) / (n_y * (n_y - 1))
    term_xy = sum(kA(X_feats[i], Y_feats[j]) for i in range(n_x) for j in range(n_y)) / (n_x * n_y)
    u_stat = term_xx - 2 * term_xy + term_yy

    # V-stat = ||bar_X - bar_Y||_{K_mod}^2 >= 0!
    bar_X = [sum(x[k] for x in X_feats) / n_x for k in range(3)]
    bar_Y = [sum(y[k] for y in Y_feats) / n_y for k in range(3)]
    delta_bar = [bar_X[k] - bar_Y[k] for k in range(3)]
    v_stat = quad(K_mod, delta_bar)
    assert v_stat >= 0
    # Verify exact algebraic relation between V-stat and U-stat via diagonal self-terms:
    diag_x = sum(kA(x, x) for x in X_feats)
    diag_y = sum(kA(y, y) for y in Y_feats)
    reconstructed_v = (
        (n_x - 1) * term_xx / n_x + diag_x / (n_x * n_x)
        - 2 * term_xy
        + (n_y - 1) * term_yy / n_y + diag_y / (n_y * n_y)
    )
    assert v_stat == reconstructed_v
    checks += 1

    # Check 3: lem:rej_rule_equi permutation p-value equivalence across R = 9 sorted stats
    perms = [Fraction(k, 10) for k in range(1, 10)]  # [0.1, ..., 0.9]
    R = len(perms)
    for alpha in (Fraction(1, 10), Fraction(1, 5), Fraction(3, 10)):
        # Level alpha => index floor((1 - alpha)*(R + 1)): e.g. for alpha=0.2, 0.8*10 = 8 -> perms[7] = 0.8
        # Count >= T_0 is # {r : perms[r] >= T_0}: strictly exceeding perms[k_thr] iff p_tilde <= alpha!
        # Verify on strict distinct test candidates not hitting ties cleanly:
        idx_q = int((1 - alpha) * (R + 1))  # 1-based position among R+1 values
        q_hat = perms[idx_q - 1]
        for T0 in (Fraction(5, 100), Fraction(15, 100), Fraction(75, 100), Fraction(85, 100), Fraction(95, 100)):
            c_ge = sum(1 for v in perms if v >= T0)
            p_tilde = Fraction(c_ge + 1, R + 1)
            assert (p_tilde <= alpha) == (T0 > q_hat)
    checks += 1

    payload = {
        "eta2_sq": str(eta2_sq),
        "u_stat": str(u_stat),
        "v_stat": str(v_stat),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
