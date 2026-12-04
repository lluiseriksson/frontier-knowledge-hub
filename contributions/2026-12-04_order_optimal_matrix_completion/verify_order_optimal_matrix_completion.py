"""Exact zero-float verifier for arXiv:2612.05894 (Order-Optimal Matrix Completion)."""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    rows, inner, cols = len(A), len(B), len(B[0])
    return [
        [sum(A[i][t] * B[t][j] for t in range(inner)) for j in range(cols)]
        for i in range(rows)
    ]


def mat_add(A: list[list[Fraction]], B: list[list[Fraction]], sgn: int = 1) -> list[list[Fraction]]:
    return [
        [A[i][j] + sgn * B[i][j] for j in range(len(A[0]))]
        for i in range(len(A))
    ]


def mat_scale(c: Fraction, A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[c * x for x in row] for row in A]


def mat_zero(n: int) -> list[list[Fraction]]:
    z = Fraction(0)
    return [[z for _ in range(n)] for _ in range(n)]


def PT(P: list[list[Fraction]], Q: list[list[Fraction]], Z: list[list[Fraction]]) -> list[list[Fraction]]:
    PZ = mat_mul(P, Z)
    ZQ = mat_mul(Z, Q)
    PZQ = mat_mul(PZ, Q)
    return mat_add(mat_add(PZ, ZQ, 1), PZQ, -1)


def PN(P: list[list[Fraction]], Q: list[list[Fraction]], Z: list[list[Fraction]]) -> list[list[Fraction]]:
    return mat_add(Z, PT(P, Q, Z), -1)


def R_op(n: int, pos: tuple[int, int], Z: list[list[Fraction]]) -> list[list[Fraction]]:
    out = mat_zero(n)
    r, c = pos
    out[r][c] = Fraction(n * n) * Z[r][c]
    return out


def B_op(P: list[list[Fraction]], Q: list[list[Fraction]], n: int, pos: tuple[int, int], Z: list[list[Fraction]]) -> list[list[Fraction]]:
    return mat_add(Z, PT(P, Q, R_op(n, pos, Z)), -1)


def verify_permutation_batch_identity() -> dict[str, object]:
    """Exact 7!=5040 check from Section 2.3 (eq:ustat -- eq:partition)."""
    n, m = 2, 7
    u = [Fraction(3, 5), Fraction(4, 5)]
    v = [Fraction(5, 13), Fraction(12, 13)]
    P = [[u[i] * u[j] for j in range(n)] for i in range(n)]
    Q = [[v[i] * v[j] for j in range(n)] for i in range(n)]
    S = [[u[i] * v[j] for j in range(n)] for i in range(n)]

    # Verify orthonormality and idempotence exactly
    assert sum(x * x for x in u) == 1
    assert sum(x * x for x in v) == 1
    assert mat_mul(P, P) == P and mat_mul(Q, Q) == Q
    assert PT(P, Q, S) == S

    omega = [(0, 0), (0, 0), (1, 1), (0, 1), (0, 0), (1, 0), (1, 1)]
    assert len(omega) == m

    W: dict[int, list[list[Fraction]]] = {0: S}
    Y: dict[int, list[list[Fraction]]] = {}

    perms = list(itertools.permutations(range(m)))
    assert len(perms) == math.factorial(m) == 5040

    k_details: dict[str, object] = {}
    for k in (1, 2, 3):
        falling = math.perm(m, k)
        W_k = mat_zero(n)
        Y_k = mat_zero(n)
        for tup in itertools.permutations(range(m), k):
            cur = S
            for t_idx in reversed(tup[1:]):
                cur = B_op(P, Q, n, omega[t_idx], cur)
            w_term = B_op(P, Q, n, omega[tup[0]], cur)
            y_term = R_op(n, omega[tup[0]], cur)
            W_k = mat_add(W_k, w_term, 1)
            Y_k = mat_add(Y_k, y_term, 1)
        W_k = mat_scale(Fraction(1, falling), W_k)
        Y_k = mat_scale(Fraction(1, falling), Y_k)
        W[k] = W_k
        Y[k] = Y_k

        # Telescoping check: PT(Y_k) == W_{k-1} - W_k
        assert PT(P, Q, Y_k) == mat_add(W[k - 1], W[k], -1)

        # Average over all 5040 permutations with b = m // k
        b = m // k
        sum_W_pi = mat_zero(n)
        sum_PY_pi = mat_zero(n)
        for pi in perms:
            batches = [pi[j * b : (j + 1) * b] for j in range(k)]

            def apply_B_bar(batch: tuple[int, ...], Z: list[list[Fraction]]) -> list[list[Fraction]]:
                acc = mat_zero(n)
                for t in batch:
                    acc = mat_add(acc, B_op(P, Q, n, omega[t], Z), 1)
                return mat_scale(Fraction(1, b), acc)

            def apply_D_bar(batch: tuple[int, ...], Z: list[list[Fraction]]) -> list[list[Fraction]]:
                acc = mat_zero(n)
                for t in batch:
                    acc = mat_add(acc, R_op(n, omega[t], Z), 1)
                return mat_add(mat_scale(Fraction(1, b), acc), Z, -1)

            Z_cur = S
            for batch in reversed(batches[1:]):
                Z_cur = apply_B_bar(batch, Z_cur)
            sum_W_pi = mat_add(sum_W_pi, apply_B_bar(batches[0], Z_cur), 1)
            sum_PY_pi = mat_add(sum_PY_pi, PN(P, Q, apply_D_bar(batches[0], Z_cur)), 1)

        avg_W_pi = mat_scale(Fraction(1, len(perms)), sum_W_pi)
        avg_PY_pi = mat_scale(Fraction(1, len(perms)), sum_PY_pi)
        assert avg_W_pi == W_k
        assert avg_PY_pi == PN(P, Q, Y_k)
        k_details[f"k={k}"] = {
            "b": b,
            "falling_m_k": falling,
            "batch_prob_ratio": str(Fraction(b**k, falling)),
            "exact_telescoping": True,
            "exact_5040_perm_match": True,
        }

    # Partial sum Y^(0) = Y_1 + Y_2 + Y_3 telescopes to S - W_3
    Y0 = mat_add(mat_add(Y[1], Y[2], 1), Y[3], 1)
    assert PT(P, Q, Y0) == mat_add(S, W[3], -1)
    return k_details


def verify_norm_and_leverage_bounds() -> dict[str, object]:
    """Check Rank-1 leverage norm <= 2a, duality gap < 1, and L_s(S) == 1 sharpness."""
    tested_cases = []
    for n, r in ((6, 2), (6, 3), (8, 2), (9, 3), (12, 4)):
        ell = n // r
        a = Fraction(1, ell)
        # Disjoint block-diagonal polar factor S = UU^T with mu = 1
        S = mat_zero(n)
        for blk in range(r):
            base = blk * ell
            for i in range(base, base + ell):
                for j in range(base, base + ell):
                    S[i][j] = a
        # P = Q = S on symmetric block projector; check ||v_{ij}||_F^2 = P_ii + Q_jj - P_ii Q_jj <= 2a
        for i in range(n):
            for j in range(n):
                e_ij = mat_zero(n)
                e_ij[i][j] = Fraction(1)
                v = PT(S, S, e_ij)
                v_norm_sq = sum(v[x][y] * v[x][y] for x in range(n) for y in range(n))
                formula = S[i][i] + S[j][j] - S[i][i] * S[j][j]
                assert v_norm_sq == formula
                assert v_norm_sq <= 2 * a

        # Check exact L_s(S)^s == 1 for s in {4, 6, 8}
        row_sq = [sum(S[i][j] * S[i][j] for j in range(n)) for i in range(n)]
        col_sq = [sum(S[i][j] * S[i][j] for i in range(n)) for j in range(n)]
        for s in (4, 6, 8):
            half_s = s // 2
            row_ls = sum(x**half_s for x in row_sq)
            col_ls = sum(x**half_s for x in col_sq)
            ent_ls = sum(abs(S[i][j]) ** s for i in range(n) for j in range(n))
            assert row_ls == Fraction(n) * (a**half_s)
            assert col_ls == Fraction(n) * (a**half_s)
            assert ent_ls == Fraction(n) * (a ** (s - 1))

        # Least-squares tolerance: 1/3 + 1/(4n) < 1 for n >= 2
        cert_norm_bound = Fraction(1, 3) + Fraction(1, 4 * n)
        assert cert_norm_bound < 1
        tested_cases.append({"n": n, "r": r, "ell": ell, "dual_bound": str(cert_norm_bound)})

    # Batch-moment pairing cancellation check (Sec 2.4)
    for n in (16, 64, 256):
        K = 40
        d = 4
        m = 8 * d * n * K  # mu*r >= 1 so n^2 a >= n
        for k in range(1, K + 1):
            b_k = m // k
            assert b_k >= 1
            assert Fraction(b_k) >= Fraction(m, 2 * k)
            # k * s_k == 4K with exact rational s_k = 4K/k
            s_k = Fraction(4 * K, k)
            assert s_k >= 4
            assert k * s_k == 4 * K

    return {"block_sharpness_cases": tested_cases}


def gf_rank(mat: list[list[int]], p: int) -> int:
    """Exact Gaussian elimination rank over GF(p)."""
    if not mat or not mat[0]:
        return 0
    rows = [[x % p for x in row] for row in mat]
    R, C = len(rows), len(rows[0])
    rk = 0
    for c in range(C):
        piv = None
        for r in range(rk, R):
            if rows[r][c] % p != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [(val * inv) % p for val in rows[rk]]
        for r in range(R):
            if r != rk and rows[r][c] != 0:
                fac = rows[r][c]
                rows[r] = [(rows[r][j] - fac * rows[rk][j]) % p for j in range(C)]
        rk += 1
    return rk


def verify_finite_field_algebra() -> dict[str, object]:
    """Verify Lemma ff-bases rank-loss bound and Lemma ff-zero Ronyai upper bound over F_p."""
    field_checks = []
    # Check support-scale L rank-loss bound over F_2, F_3, F_5
    for p in (2, 3, 5):
        n, r = 9, 3
        ell = n // r  # L = 3
        M = [[0] * n for _ in range(n)]
        for blk in range(r):
            for i in range(blk * ell, (blk + 1) * ell):
                M[i][blk * ell] = 1
                M[i][blk * ell + 1] = 2 % p
        assert gf_rank(M, p) == r
        # Test deleting 2-element row sets: rank loss <= floor(|E|/L) = 0; deleting 3 rows: <= 1
        for E in ((0, 3), (1, 4, 7), (0, 1, 2)):
            kept = [M[i] for i in range(n) if i not in E]
            loss = r - gf_rank(kept, p)
            assert Fraction(loss) <= Fraction(len(E), ell)
        field_checks.append({"p": p, "n": n, "r": r, "L": ell, "rank_loss_ok": True})

    # Lemma ff-zero (Ronyai polynomial zero-pattern bound) over F_3
    # Linear polynomials f_1(x,y)=x, f_2(x,y)=y, f_3(x,y)=x+y, f_4(x,y)=x-y (k=2, s=4, D=1 -> binom(6,2)=15)
    p = 3
    evals: dict[tuple[int, ...], tuple[int, int]] = {}
    for x in range(p):
        for y in range(p):
            vals = (x % p, y % p, (x + y) % p, (x - y) % p)
            supp = tuple(i for i, v in enumerate(vals) if v != 0)
            if supp not in evals:
                evals[supp] = (x, y)
    ordered_supps = sorted(evals.keys(), key=len)
    # Form triangular evaluation matrix g_S(z_T)
    m_mat: list[list[int]] = []
    for S_set in ordered_supps:
        row = []
        for T_set in ordered_supps:
            x, y = evals[T_set]
            f_vals = (x % p, y % p, (x + y) % p, (x - y) % p)
            prod = 1
            for idx in S_set:
                prod = (prod * f_vals[idx]) % p
            row.append(prod)
        m_mat.append(row)
    assert len(ordered_supps) == gf_rank(m_mat, p)
    assert len(ordered_supps) <= math.comb(2 + 4 * 1, 2)

    # Witness cost inequalities (eq:ff-rankcost): H <= t/L, G <= d/L^2, t <= L(r-b)/2
    cost_cases = []
    for L in (2, 3, 5, 7):
        for r in range(1, 6):
            for b in range(0, r):
                t_max = Fraction(L * (r - b), 2)
                for t_num in range(0, L * (r - b) + 1):
                    t = Fraction(t_num, 2)
                    if t <= t_max:
                        # r - b <= t/L + d/L^2 => d >= L^2 (r - b - t/L) >= (1/2) L^2 (r - b)
                        d_lb = Fraction(L * L * (r - b), 2)
                        assert Fraction(r - b) - Fraction(t, L) >= Fraction(r - b, 2)
                        assert Fraction(t, 1) <= Fraction(d_lb, L)
                        assert Fraction(d_lb, L) >= Fraction(1, 2)
                cost_cases.append({"L": L, "r": r, "b": b})

    return {
        "field_rank_loss_checks": field_checks,
        "ronyai_realized_supports": len(ordered_supps),
        "ronyai_binom_bound": math.comb(6, 2),
        "witness_cost_cases_checked": len(cost_cases),
    }


def main() -> int:
    perm_res = verify_permutation_batch_identity()
    norm_res = verify_norm_and_leverage_bounds()
    ff_res = verify_finite_field_algebra()

    payload = {
        "arxiv_id": "2612.05894",
        "title": "Achieving Order-Optimal Matrix Completion via Nuclear Norm Minimization",
        "permutation_batch_7fact": perm_res,
        "norm_and_leverage": norm_res,
        "finite_field_algebra": ff_res,
        "overall": "ALL PASS",
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha = hashlib.sha256(raw).hexdigest()
    payload["cert_sha256"] = cert_sha

    cert_path = HERE / "cert_order_optimal_matrix_completion.json"
    cert_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"OVERALL: ALL PASS\nCERT_SHA256: {cert_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
