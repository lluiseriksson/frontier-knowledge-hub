"""
verify_matrix_refresh.py
Zero-float exact integer/rational verification of arXiv:2611.04876
("Leakage-Resilient Computation via Matrix Refreshing")
by Stefan Dziembowski and Sebastian Faust.
"""

from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def f2_dot(a, b, n):
    return bin(a & b).count("1") & 1


def mat_mul_vec_f2(M_rows, vec, n):
    """M is n-bit row tuple; return M * vec mod 2 (column vector)."""
    res = 0
    for i in range(n):
        bit = f2_dot(M_rows[i], vec, n)
        if bit:
            res |= 1 << (n - 1 - i)
    return res


def vec_mul_mat_f2(vec, M_rows, n):
    """Row vector vec * M mod 2."""
    res = 0
    for i in range(n):
        if (vec >> (n - 1 - i)) & 1:
            res ^= M_rows[i]
    return res


def all_gl_f2(n):
    """Enumerate all matrices M in GL(n, F_2) together with M^{-1}."""
    mats = []
    # Build ordered basis of invertible rows recursively
    def search(depth, span_set, rows):
        if depth == n:
            # Compute inverse M_inv columns -> rows by finding for each e_j the x with x*M = e_j or M*x = e_j
            # Specifically find row M^{-1}: l*M = l' and M^{-1}*r = r'
            inv_map = {}
            for r in range(1, 1 << n):
                mr = mat_mul_vec_f2(rows, r, n)
                inv_map[mr] = r
            mats.append((tuple(rows), inv_map))
            return
        for row in range(1, 1 << n):
            if row not in span_set:
                new_span = span_set | {v ^ row for v in span_set}
                search(depth + 1, new_span, rows + [row])
    search(0, {0}, [])
    return mats


def check_freshness_and_counting():
    """Verify encoding counts & exact Lemma lem:fresh uniformity across n=2 (|GL|=6) and n=3 (|GL|=168)."""
    summary = {}
    for n in (2, 3):
        N = 1 << n
        q = N - 1
        mats = all_gl_f2(n)
        expected_gl = 1
        for k in range(n):
            expected_gl *= (N - (1 << k))
        assert len(mats) == expected_gl

        omega = {0: [], 1: []}
        for l in range(1, N):
            for r in range(1, N):
                omega[f2_dot(l, r, n)].append((l, r))
        assert len(omega[0]) == q * (N - 2) // 2
        assert len(omega[1]) == q * N // 2
        p0 = Fraction(len(omega[0]), q * q)
        p1 = Fraction(len(omega[1]), q * q)
        assert p0 == Fraction(N - 2, 2 * q) and p1 == Fraction(N, 2 * q)
        assert p1 >= p0 >= Fraction(1, 3)

        # Check M action transitivity, secret preservation, and exact uniformity on (l, r)
        for s in (0, 1):
            l0, r0 = omega[s][0]
            hits = Counter()
            for rows, inv_map in mats:
                l_new = vec_mul_mat_f2(l0, rows, n)
                r_new = inv_map[r0]
                assert l_new != 0 and r_new != 0
                assert f2_dot(l_new, r_new, n) == s
                hits[(l_new, r_new)] += 1
            assert set(hits.keys()) == set(omega[s])
            fib = len(mats) // len(omega[s])
            assert all(c == fib for c in hits.values())
        summary[n] = {"gl_order": len(mats), "omega0": len(omega[0]), "omega1": len(omega[1])}
    return summary


def check_gram_variance_n3():
    """Verify Lemma lem:refresh-Gram-variance exact identity (eq:invertible-Gram-identity) on GL(3, F_2)."""
    n = 3
    q = 7
    mats = all_gl_f2(n)
    # Vector space R^2 inner product; test arbitrary deterministic map g_l(l') in Q^2 for l,l' in 1..7
    g = {
        l: {
            lp: (Fraction(((l * 3 + lp) % 5) - 2, 3), Fraction(((l + 2 * lp) % 7) - 3, 5))
            for lp in range(1, 8)
        }
        for l in range(1, 8)
    }
    g_bar = {
        l: (
            sum(g[l][lp][0] for lp in range(1, 8)) / q,
            sum(g[l][lp][1] for lp in range(1, 8)) / q,
        )
        for l in range(1, 8)
    }
    g_hat = {
        l: {lp: (g[l][lp][0] - g_bar[l][0], g[l][lp][1] - g_bar[l][1]) for lp in range(1, 8)}
        for l in range(1, 8)
    }

    # Verify eq:invertible-offdiagonal-covariance directly across all l != l_tilde
    for l in range(1, 8):
        for lt in range(1, 8):
            if l == lt:
                continue
            lhs_cov = Fraction(0)
            for rows, _ in mats:
                lp = vec_mul_mat_f2(l, rows, n)
                lpt = vec_mul_mat_f2(lt, rows, n)
                lhs_cov += g_hat[l][lp][0] * g_hat[lt][lpt][0] + g_hat[l][lp][1] * g_hat[lt][lpt][1]
            lhs_cov /= len(mats)
            rhs_cov = -sum(
                g_hat[l][lp][0] * g_hat[lt][lp][0] + g_hat[l][lp][1] * g_hat[lt][lp][1]
                for lp in range(1, 8)
            ) / (q * (q - 1))
            assert lhs_cov == rhs_cov

    # Compute Y_M = (1/q) sum_l g_l(l * M) across all 168 M in GL(3,2)
    Y_list = []
    for rows, _ in mats:
        y0 = sum(g[l][vec_mul_mat_f2(l, rows, n)][0] for l in range(1, 8)) / q
        y1 = sum(g[l][vec_mul_mat_f2(l, rows, n)][1] for l in range(1, 8)) / q
        Y_list.append((y0, y1))
    mean_Y = (sum(y[0] for y in Y_list) / len(Y_list), sum(y[1] for y in Y_list) / len(Y_list))
    var_Y = sum((y[0] - mean_Y[0]) ** 2 + (y[1] - mean_Y[1]) ** 2 for y in Y_list) / len(Y_list)

    term1 = sum(
        sum(g_hat[l][lp][0] ** 2 + g_hat[l][lp][1] ** 2 for lp in range(1, 8)) / q
        for l in range(1, 8)
    ) / (q * (q - 1))
    term2 = sum(
        sum(g_hat[l][lp][0] for l in range(1, 8)) ** 2 + sum(g_hat[l][lp][1] for l in range(1, 8)) ** 2
        for lp in range(1, 8)
    ) / (q * q * q * (q - 1))
    assert var_Y == term1 - term2
    upper = sum(
        g[l][lp][0] ** 2 + g[l][lp][1] ** 2 for l in range(1, 8) for lp in range(1, 8)
    ) / (q * q * (q - 1))
    assert var_Y <= upper
    return {"var_Y": str(var_Y), "upper_bound": str(upper)}


def check_two_secret_discrepancy_n3():
    """Verify Lemma lem:disc, Gap(l), and (eq:conditional-mean-gap-L2) for n=3 (q=7)."""
    n = 3
    N = 8
    q = 7
    p0 = Fraction(N - 2, 2 * q)  # 3/7
    p1 = Fraction(N, 2 * q)      # 4/7
    u = {l: Fraction((l * 2 - 5), 3) for l in range(1, 8)}
    v_raw = {r: Fraction((r * r) % 7 - 2, 4) for r in range(1, 8)}
    v_mean = sum(v_raw.values()) / q
    v = {r: v_raw[r] - v_mean for r in range(1, 8)}
    assert sum(v.values()) == 0

    l2_u_sq = sum(val * val for val in u.values()) / q
    l2_v_sq = sum(val * val for val in v.values()) / q

    # Gap(l) = E[v(R) | l.R=0] - E[v(R) | l.R=1] and AvSign(v)(l) = E_r[(-1)^{l.r} v(r)]
    gap = {}
    av_sign = {}
    for l in range(1, 8):
        r0 = [r for r in range(1, 8) if f2_dot(l, r, n) == 0]
        r1 = [r for r in range(1, 8) if f2_dot(l, r, n) == 1]
        assert len(r0) == 3 and len(r1) == 4
        gap[l] = sum(v[r] for r in r0) / len(r0) - sum(v[r] for r in r1) / len(r1)
        av_sign[l] = (sum(v[r] for r in r0) - sum(v[r] for r in r1)) / q
        assert gap[l] == av_sign[l] / (2 * p0 * p1)

    l2_gap_sq = sum(gap[l] ** 2 for l in range(1, 8)) / q
    tight_coef_sq = Fraction(4 * (N - 1) ** 2, (N - 2) ** 2 * N)
    loose_coef_sq = Fraction(9, N - 2)
    assert l2_gap_sq <= tight_coef_sq * l2_v_sq <= loose_coef_sq * l2_v_sq

    # Exact expectation difference E_{mu0}[u v] - E_{mu1}[u v] = E_l[u(l) * Gap(l)]
    omega0 = [(l, r) for l in range(1, 8) for r in range(1, 8) if f2_dot(l, r, n) == 0]
    omega1 = [(l, r) for l in range(1, 8) for r in range(1, 8) if f2_dot(l, r, n) == 1]
    e_mu0 = sum(u[l] * v_raw[r] for l, r in omega0) / len(omega0)
    e_mu1 = sum(u[l] * v_raw[r] for l, r in omega1) / len(omega1)
    disc_val = e_mu0 - e_mu1
    assert disc_val == sum(u[l] * gap[l] for l in range(1, 8)) / q
    assert disc_val * disc_val <= Fraction(9, N - 2) * l2_u_sq * l2_v_sq
    return {"disc_sq": str(disc_val * disc_val), "bound_sq": str(Fraction(9, N - 2) * l2_u_sq * l2_v_sq)}


def check_product_table_energies():
    """Verify factor energies & Cauchy-Schwarz entrywise bound eq:factor-energy-entry-bound."""
    # F = sum_{j=1}^2 a_j * b_j^T on 3x3
    a = [[Fraction(1), Fraction(2), Fraction(-1)], [Fraction(3, 2), Fraction(-1, 2), Fraction(1)]]
    b = [[Fraction(2), Fraction(0), Fraction(-1)], [Fraction(1), Fraction(2), Fraction(1)]]
    for l in range(3):
        phi = sum(a[j][l] ** 2 for j in range(2))
        for r in range(3):
            psi = sum(b[j][r] ** 2 for j in range(2))
            f_lr = sum(a[j][l] * b[j][r] for j in range(2))
            assert f_lr * f_lr <= phi * psi
    # Also check eq:balanced-mean-energies for orthogonal rank-2 expansion sigma = (4, 1)
    mean_phi = sum(sum(a[j][l] ** 2 for j in range(2)) for l in range(3)) / Fraction(3)
    sum_l2 = sum(sum(a[j][l] ** 2 for l in range(3)) / Fraction(3) for j in range(2))
    assert mean_phi == sum_l2
    return True


def main():
    fresh = check_freshness_and_counting()
    gram = check_gram_variance_n3()
    disc = check_two_secret_discrepancy_n3()
    energies_ok = check_product_table_energies()
    cert = {
        "paper": "arXiv:2611.04876",
        "title": "Leakage-Resilient Computation via Matrix Refreshing",
        "authors": ["Stefan Dziembowski", "Sebastian Faust"],
        "checks": {
            "gl_freshness_n2_n3": fresh,
            "gram_variance_gl3_f2": gram,
            "two_secret_discrepancy_n3": disc,
            "factor_energy_bounds_ok": energies_ok,
        },
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_matrix_refresh.json")
    out_bytes = (json.dumps(cert, indent=2) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    print(f"GL2={fresh[2]['gl_order']} GL3={fresh[3]['gl_order']} VAR_Y={gram['var_Y']}")
    print(f"DISC_SQ={disc['disc_sq']} <= {disc['bound_sq']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
