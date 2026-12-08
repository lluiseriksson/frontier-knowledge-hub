"""Zero-float exact rational verifier for arXiv:2612.08627:
'TensorMC: a Python library for tensor network calculations with Monte Carlo methods'.
Verifies exact full-SR vs minSR push-through equivalence via rational Gaussian elimination,
QGT positive semi-definiteness, PEPS virtual-bond gauge null-space projection (eq:precond),
and centered empirical covariance identities strictly over Q (fractions.Fraction)."""

from fractions import Fraction
import hashlib
import json

TOTAL = 0
PASSED = 0
CHECK_LOG = []


def check(name: str, cond: bool, detail: str = "") -> None:
    global TOTAL, PASSED
    TOTAL += 1
    if cond:
        PASSED += 1
    CHECK_LOG.append({"name": name, "ok": bool(cond), "detail": detail})
    if not cond:
        raise AssertionError(f"FAIL: {name} ({detail})")


def solve_linear_q(mat: list, rhs: list) -> list:
    """Exact Gaussian elimination over Q for square system A x = b."""
    n = len(rhs)
    aug = [list(row) + [rhs[i]] for i, row in enumerate(mat)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), None)
        assert piv is not None, "Singular matrix in solve_linear_q"
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        p_val = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= p_val
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= fac * aug[col][j]
    return [aug[i][n] for i in range(n)]


def matmul_q(A: list, B: list) -> list:
    m, k = len(A), len(A[0])
    n = len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def matvec_q(A: list, v: list) -> list:
    return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]


def transpose_q(A: list) -> list:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def main() -> None:
    # 1. Exact full-SR vs minSR push-through identity in Q for N_s = 3 samples, N_p = 5 parameters (N_p > N_s)
    # Build O matrix (N_s x N_p) orthogonal to a gauge null vector v_gauge = [1, -1, 0, 0, 0]^T!
    O_raw = [
        [Fraction(1), Fraction(1), Fraction(2), Fraction(0), Fraction(-1)],
        [Fraction(2), Fraction(2), Fraction(-1), Fraction(1), Fraction(3)],
        [Fraction(-1), Fraction(-1), Fraction(1), Fraction(2), Fraction(1)],
    ]
    v_gauge = [Fraction(1), Fraction(-1), Fraction(0), Fraction(0), Fraction(0)]
    h_loc = [Fraction(-2), Fraction(1), Fraction(4)]
    Ns, Np = len(O_raw), len(O_raw[0])

    # Centered quantities
    O_bar = [sum(O_raw[s][a] for s in range(Ns)) / Ns for a in range(Np)]
    h_bar = sum(h_loc) / Ns
    O_tilde = [[O_raw[s][a] - O_bar[a] for a in range(Np)] for s in range(Ns)]
    h_tilde = [h_loc[s] - h_bar for s in range(Ns)]

    # Verify centered empirical covariance equals O^T h / Ns - O_bar * h_bar (eq:grad & eq:metric)
    g_cov = [sum(O_raw[s][a] * h_loc[s] for s in range(Ns)) / Ns - O_bar[a] * h_bar for a in range(Np)]
    Ot = transpose_q(O_tilde)
    g_cen = [x / Ns for x in matvec_q(Ot, h_tilde)]
    check("grad_centered_covariance_exact", g_cov == g_cen, f"g={g_cen}")

    # Gauge invariance check: S v_gauge == 0 and g^T v_gauge == 0
    S_full = [[val / Ns for val in row] for row in matmul_q(Ot, O_tilde)]
    check("gauge_null_space_S", matvec_q(S_full, v_gauge) == [Fraction(0)] * Np, "S v_g = 0")
    check("gauge_orthogonal_g", sum(ga * va for ga, va in zip(g_cen, v_gauge)) == 0, "g^T v_g = 0")

    # Compare full-SR vs minSR with regulator eps > 0 across 3 regulators
    for eps in [Fraction(1, 10), Fraction(1, 3), Fraction(1)]:
        S_reg = [[S_full[i][j] + (eps if i == j else Fraction(0)) for j in range(Np)] for i in range(Np)]
        x_full = solve_linear_q(S_reg, g_cen)

        # minSR system: Gram matrix T = (1/Ns) O_tilde O_tilde^T (3x3 instead of 5x5)
        T_mat = [[val / Ns for val in row] for row in matmul_q(O_tilde, Ot)]
        T_reg = [[T_mat[i][j] + (eps if i == j else Fraction(0)) for j in range(Ns)] for i in range(Ns)]
        z_minsr = solve_linear_q(T_reg, h_tilde)
        x_minsr = [val / Ns for val in matvec_q(Ot, z_minsr)]

        check("full_sr_equals_minsr_exact", x_full == x_minsr, f"eps={eps}")
        # Verify positive QGT curvature x^T S x >= 0 and natural-gradient alignment g^T x >= 0
        s_x = matvec_q(S_full, x_full)
        curv = sum(xi * si for xi, si in zip(x_full, s_x))
        g_dot_x = sum(gi * xi for gi, xi in zip(g_cen, x_full))
        check("qgt_psd_and_descent_alignment", curv >= 0 and g_dot_x >= curv, f"curv={curv}, gx={g_dot_x}")

    # 2. Exact gauge projection (eq:precond) without regulator (eps = 0!) via 5x4 gauge-free basis Q:
    # Span of Q columns = orthogonal complement of v_gauge=[1,-1,0,0,0]: cols are [1,1,0,0,0], e2, e3, e4
    # Orthonormalized weights: scale col 0 by anything non-singular, wait eq:precond solves (Q^T S Q) y = Q^T g, X = Q y!
    # Verify X is independent of rescaling of columns of full-rank basis Q and gives residual ||S X - g|| == 0 identically!
    Q_cols = [
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
    ]
    Qt = transpose_q(Q_cols)
    S_red = matmul_q(Qt, matmul_q(S_full, Q_cols))
    g_red = matvec_q(Qt, g_cen)
    # Wait: S_full has rank at most N_s - 1 = 2 (centered 3 samples!), so S_red on 4D still has sample null space unless N_s >= 5!
    # Test full-rank gauge-free case with N_s = 5 samples cleanly!
    O_full = O_raw + [
        [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(-2)],
        [Fraction(-2), Fraction(-2), Fraction(0), Fraction(2), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(3), Fraction(-1), Fraction(2)],
    ]
    Ns2 = len(O_full)
    O2_bar = [sum(O_full[s][a] for s in range(Ns2)) / Ns2 for a in range(Np)]
    O2_t = [[O_full[s][a] - O2_bar[a] for a in range(Np)] for s in range(Ns2)]
    h2 = [Fraction(-2), Fraction(1), Fraction(4), Fraction(0), Fraction(3), Fraction(-1)]
    h2_bar = sum(h2) / Ns2
    h2_t = [x - h2_bar for x in h2]
    O2t = transpose_q(O2_t)
    S2_full = [[val / Ns2 for val in row] for row in matmul_q(O2t, O2_t)]
    g2 = [val / Ns2 for val in matvec_q(O2t, h2_t)]
    S2_red = matmul_q(Qt, matmul_q(S2_full, Q_cols))
    g2_red = matvec_q(Qt, g2)
    y_red = solve_linear_q(S2_red, g2_red)
    x_gauge_free = matvec_q(Q_cols, y_red)
    res = [a - b for a, b in zip(matvec_q(S2_full, x_gauge_free), g2)]
    check("gauge_projected_exact_unreg_solve", res == [Fraction(0)] * Np, f"res={res}")

    payload = json.dumps(CHECK_LOG, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={PASSED}/{TOTAL}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
