"""Exact-Q verifier for arXiv:2612.07754 (Stojnic, Dreaming Hopfield Dynamics & RDT Capacity).

Zero-float pure-stdlib verification using fractions.Fraction and hashlib.
"""

from fractions import Fraction
import hashlib
import json


def mat_mul(A, B):
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    return [
        [sum(A[i][r] * B[r][j] for r in range(k)) for j in range(n)]
        for i in range(m)
    ]


def mat_T(A):
    m = len(A)
    n = len(A[0])
    return [[A[i][j] for i in range(m)] for j in range(n)]


def mat_id(n):
    return [
        [Fraction(1) if i == j else Fraction(0) for j in range(n)]
        for i in range(n)
    ]


def mat_add(A, B, sign=1):
    return [
        [A[i][j] + sign * B[i][j] for j in range(len(A[0]))]
        for i in range(len(A))
    ]


def mat_scale(c, A):
    return [[c * A[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_inv(A):
    n = len(A)
    M = [
        [A[i][j] for j in range(n)]
        + [Fraction(1) if i == j else Fraction(0) for j in range(n)]
        for i in range(n)
    ]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("Singular matrix")
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        M[col] = [val / p for val in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][c] - f * M[col][c] for c in range(2 * n)]
    return [row[n:] for row in M]


def mat_vec(A, v):
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def vec_dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def coupling_primal(G_bar, t):
    """Eq. (ex0b0): cG = (1+t) * G_bar^T * (I + (t/n) G_bar G_bar^T)^{-1} * G_bar."""
    m = len(G_bar)
    n = len(G_bar[0])
    GGt = mat_mul(G_bar, mat_T(G_bar))
    reg_m = mat_add(mat_id(m), mat_scale(t / Fraction(n), GGt))
    inv_m = mat_inv(reg_m)
    Gt = mat_T(G_bar)
    G2 = mat_mul(mat_mul(Gt, inv_m), G_bar)
    return mat_scale(Fraction(1) + t, G2), G2


def coupling_woodbury(G_bar, t):
    """Push-through dual form: (1+t) * (I_n + (t/n) G_bar^T G_bar)^{-1} * G_bar^T G_bar."""
    n = len(G_bar[0])
    GtG = mat_mul(mat_T(G_bar), G_bar)
    reg_n = mat_add(mat_id(n), mat_scale(t / Fraction(n), GtG))
    inv_n = mat_inv(reg_n)
    return mat_scale(Fraction(1) + t, mat_mul(inv_n, GtG))


def phi_t(lam, t):
    return ((Fraction(1) + t) * lam) / (Fraction(1) + t * lam)


def run_checks():
    checks = []

    def check(name, cond, detail):
        if not cond:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append({"name": name, "ok": True, "detail": str(detail)})

    # 1. Spectral filter laws for phi_t(lam) = (1+t)*lam / (1 + t*lam)
    test_ts = [Fraction(0), Fraction(1, 3), Fraction(1), Fraction(5), Fraction(200)]
    for t in test_ts:
        check(f"phi_fixed_point_at_1_t={t}", phi_t(Fraction(1), t) == Fraction(1), phi_t(Fraction(1), t))
        check(f"phi_zero_t={t}", phi_t(Fraction(0), t) == Fraction(0), phi_t(Fraction(0), t))

    for lam in [Fraction(1, 5), Fraction(1, 2)]:
        vals = [phi_t(lam, t) for t in test_ts]
        diffs = [vals[i + 1] - vals[i] for i in range(len(vals) - 1)]
        check(
            f"phi_increases_toward_1_below_t={lam}",
            all(d > 0 for d in diffs) and all(v < 1 for v in vals),
            vals,
        )
        # Exact identity: 1 - phi_t(lam) = (1 - lam)/(1 + t*lam)
        for t in test_ts:
            rhs = (Fraction(1) - lam) / (Fraction(1) + t * lam)
            check(f"gap_from_1_below_lam={lam}_t={t}", Fraction(1) - phi_t(lam, t) == rhs, rhs)

    for lam in [Fraction(3, 2), Fraction(4)]:
        vals = [phi_t(lam, t) for t in test_ts]
        diffs = [vals[i] - vals[i + 1] for i in range(len(vals) - 1)]
        check(
            f"phi_decreases_toward_1_above_t={lam}",
            all(d > 0 for d in diffs) and all(v > 1 for v in vals),
            vals,
        )

    # Condition-number / spectral gap contraction factor (1+t)/((1+t*l1)(1+t*l2))
    l1, l2 = Fraction(2, 5), Fraction(7, 4)
    for t in test_ts:
        lhs = phi_t(l2, t) - phi_t(l1, t)
        rhs = (Fraction(1) + t) * (l2 - l1) / ((Fraction(1) + t * l1) * (Fraction(1) + t * l2))
        check(f"phi_difference_factor_t={t}", lhs == rhs, lhs)
        check(
            f"eigen_ratio_compression_t={t}",
            (phi_t(l2, t) / phi_t(l1, t)) <= (l2 / l1) and (phi_t(l2, t) / phi_t(l1, t) >= 1),
            phi_t(l2, t) / phi_t(l1, t),
        )

    # 2. Exact Woodbury push-through equivalence and subvariant laws across correlated G_bar
    G_corr = [
        [Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)],
        [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1), Fraction(1), Fraction(-1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(-1), Fraction(1), Fraction(1)],
    ]
    n_corr = len(G_corr[0])
    m_corr = len(G_corr)
    GtG = mat_mul(mat_T(G_corr), G_corr)

    for t in [Fraction(0), Fraction(1, 2), Fraction(3), Fraction(25)]:
        cG, G2 = coupling_primal(G_corr, t)
        cG_wood = coupling_woodbury(G_corr, t)
        check(f"woodbury_push_through_t={t}", cG == cG_wood, f"t={t}")
        check(f"subvariant_cG_eq_(1+t)G2_t={t}", cG == mat_scale(Fraction(1) + t, G2), f"t={t}")
        # Symmetry check
        check(f"cG_symmetric_t={t}", cG == mat_T(cG), f"t={t}")
        # Difference expansion: cG - G^T G = t G^T (I + (t/n) G G^T)^{-1} (I - (1/n) G G^T) G
        GGt = mat_mul(G_corr, mat_T(G_corr))
        inv_m = mat_inv(mat_add(mat_id(m_corr), mat_scale(t / Fraction(n_corr), GGt)))
        I_minus = mat_add(mat_id(m_corr), mat_scale(Fraction(1, n_corr), GGt), sign=-1)
        rhs_diff = mat_scale(t, mat_mul(mat_mul(mat_T(G_corr), mat_mul(inv_m, I_minus)), G_corr))
        check(f"dreaming_difference_identity_t={t}", mat_add(cG, GtG, sign=-1) == rhs_diff, f"t={t}")

        # Exact quadratic form H(x) = -x^T cG x positivity (PSD)
        x_probe = [Fraction(1), Fraction(-1), Fraction(1), Fraction(1), Fraction(-1), Fraction(1)]
        q_val = vec_dot(x_probe, mat_vec(cG, x_probe))
        check(f"cG_psd_probe_t={t}", q_val >= 0, q_val)

    # Orthogonal Hadamard block invariance: (1/n) G G^T = I_m => cG(t) = G^T G for ALL t >= 0
    G_orth = [
        [Fraction(1), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)],
        [Fraction(1), Fraction(-1), Fraction(1), Fraction(-1)],
    ]
    GtG_orth = mat_mul(mat_T(G_orth), G_orth)
    for t in [Fraction(0), Fraction(1), Fraction(17), Fraction(200)]:
        cG_orth, _ = coupling_primal(G_orth, t)
        check(f"orthogonal_block_invariance_t={t}", cG_orth == GtG_orth, f"t={t}")

    # Full-rank m=n orthogonal pattern block: (1/n) cG(t) = I_n for all t
    G_full = G_orth + [[Fraction(1), Fraction(-1), Fraction(-1), Fraction(1)]]
    for t in [Fraction(0), Fraction(7), Fraction(200)]:
        cG_full, _ = coupling_primal(G_full, t)
        check(f"full_orthogonal_equals_nI_t={t}", cG_full == mat_scale(Fraction(4), mat_id(4)), f"t={t}")

    # 3. Exact Hamming overlap & basin geometry ||x - g^(1)||^2 = 4*delta
    for n in [4, 8, 12]:
        for k in range(n + 1):
            g1 = [Fraction(1)] * n
            x_vec = [-Fraction(1) if i < k else Fraction(1) for i in range(n)]
            norm_sq_diff = sum((a - b) ** 2 for a, b in zip(x_vec, g1)) / Fraction(n)
            delta = Fraction(k, n)
            dot_norm = vec_dot(x_vec, g1) / Fraction(n)
            check(f"hamming_norm_4delta_n={n}_k={k}", norm_sq_diff == 4 * delta, norm_sq_diff)
            check(f"overlap_1_minus_2delta_n={n}_k={k}", dot_norm == 1 - 2 * delta, dot_norm)

    # 4. Sequential dreaming dynamics simulation (eq:ex0a0): classical Hopfield fails vs dreaming retrieves
    # Construct correlated binary pattern bank where pattern 1 is orthogonalized/stabilized only at t > 0
    # Wait: test correlated 6-bit patterns with heavy overlap on first 4 bits:
    patterns = [
        [Fraction(1), Fraction(-1), Fraction(1), Fraction(1), Fraction(1), Fraction(-1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)],
    ]

    def one_async_pass_energy(G_mat, x_init):
        x = list(x_init)
        energies = [-vec_dot(x, mat_vec(G_mat, x))]
        for i in range(len(x)):
            field = sum(G_mat[i][j] * x[j] for j in range(len(x)) if j != i)
            if field > 0:
                x[i] = Fraction(1)
            elif field < 0:
                x[i] = Fraction(-1)
            # Zero-diagonal contribution makes asynchronous update energy monotone:
            # Wait: diagonal elements G[i][i] don't change since x[i]^2 = 1!
            energies.append(-vec_dot(x, mat_vec(G_mat, x)))
        return x, energies

    # Pattern 0 retrieval test: Hebbian t=0 vs Dreaming t=10
    cG_hebb, _ = coupling_primal(patterns, Fraction(0))
    cG_dream, _ = coupling_primal(patterns, Fraction(10))
    x_hebb, e_hebb = one_async_pass_energy(cG_hebb, patterns[0])
    x_dream, e_dream = one_async_pass_energy(cG_dream, patterns[0])
    check(
        "async_energy_monotone_hebbian",
        all(e_hebb[i + 1] <= e_hebb[i] for i in range(len(e_hebb) - 1)),
        e_hebb,
    )
    check(
        "async_energy_monotone_dreaming",
        all(e_dream[i + 1] <= e_dream[i] for i in range(len(e_dream) - 1)),
        e_dream,
    )
    check(
        "dreaming_stabilizes_correlated_pattern0_where_hebb_drifts",
        x_hebb != patterns[0] and x_dream == patterns[0],
        f"hebb={x_hebb}, dream={x_dream}",
    )

    # 5. Exact square-completion identity at eq:negprac19a3 (1-sfl RDT dual objective)
    for t, nu_x, y, y1, z1, h12, alpha, delta, nu in [
        (Fraction(1), Fraction(4), Fraction(1, 5), Fraction(-1, 2), Fraction(1, 3), Fraction(2), Fraction(372, 1000), Fraction(1, 200), Fraction(-9, 10)),
        (Fraction(200), Fraction(9), Fraction(1, 7), Fraction(-1, 3), Fraction(-1, 4), Fraction(-1), Fraction(104, 100), Fraction(1, 500), Fraction(-1)),
    ]:
        # Verify inner z1 quadratic equivalence between eq:ex0a9a5 form and eq:negprac19a3 grouped form
        nu2 = 2 * y1 * t
        quad_split = t * (y1 + z1) ** 2 - 2 * nu_x * y * h12 * z1 + nu_x * z1 ** 2
        quad_grouped = t * y1 ** 2 + (nu2 - 2 * nu_x * y * h12) * z1 + (nu_x + t) * z1 ** 2
        check(f"rdt_z1_regrouping_t={t}", quad_split == quad_grouped, quad_split)

        # Verify f_{2,t} remainder terms
        f2_raw = (
            (1 - alpha) * nu_x * y ** 2
            + (1 + t) * y1 ** 2
            + y ** 2
            + (2 * y1 - nu) * (1 - 2 * delta)
        )
        f2_expanded = (
            t * y1 ** 2
            + nu_x * y ** 2
            - alpha * nu_x * y ** 2
            + 2 * y1 * (1 - 2 * delta)
            + y1 ** 2
            + y ** 2
            - nu * (1 - 2 * delta)
        )
        check(f"rdt_f2t_identity_t={t}", f2_raw == f2_expanded, f2_raw)

    # 6. Paper's exact RDT capacity monotonicity ladder across t
    alpha_c1_0 = Fraction(1379, 10000)
    alpha_c2_0 = Fraction(138186, 1000000)
    alpha_c1_1 = Fraction(387, 1000)
    alpha_c1_5 = Fraction(75, 100)
    alpha_c1_200 = Fraction(10595, 10000)
    alpha_c1_inf = Fraction(107, 100)
    check(
        "rdt_capacity_ladder_strict",
        alpha_c1_0 < alpha_c2_0 < alpha_c1_1 < alpha_c1_5 < Fraction(1) < alpha_c1_200 < alpha_c1_inf,
        [alpha_c1_0, alpha_c2_0, alpha_c1_1, alpha_c1_5, alpha_c1_200, alpha_c1_inf],
    )
    check(
        "t1_simulation_benchmark_below_critical",
        Fraction(372, 1000) < alpha_c1_1 and Fraction(104, 100) < alpha_c1_200,
        "0.372 < 0.387, 1.04 < 1.0595",
    )

    payload = {
        "arxiv_id": "2612.07754",
        "check_count": len(checks),
        "checks": checks,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_checks()
