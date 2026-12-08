"""Pure-stdlib exact-Q linear SEM & Markov Equivalence Class PRiM score verifier for arXiv:2612.09795:
Xichen Guo et al. -- 'Discovering Multiple Root Causes with Few Anomalous Samples'.
Zero floats; exact matrix inversion (I - B)^{-1}, observational covariance Sigma = (I-B)^{-1} D (I-B)^{-T},
exact Example 2 Z-score failure (Z_3^2 - Z_2^2 = 3/10 * delta_2^2 > 0) vs PRiM exact isolation of X_2,
exact Example 3 non-identifiability (delta=(1,1,0) absorbed in X_3 -> X_2 -> X_1 with det invariance=1),
and Non-Absorption recovery breaking the tie when delta=(1,2,0) (supp size 3 > 2)."""

from fractions import Fraction
import hashlib

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


def mat_mul(A, B):
    m, k_dim, n = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(k_dim)) for j in range(n)] for i in range(m)]


def mat_vec(A, v):
    return [sum(row[j] * v[j] for j in range(len(v))) for row in A]


def mat_T(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def mat_inv_lower_or_general(M):
    n = len(M)
    aug = [M[i][:] + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if aug[r][col] != 0), -1)
        chk(piv != -1, "invertible covariance/mixing matrix")
        aug[col], aug[piv] = aug[piv], aug[col]
        inv = 1 / aug[col][col]
        for j in range(2 * n):
            aug[col][j] *= inv
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(2 * n):
                    aug[r][j] -= fac * aug[col][j]
    return [row[n:] for row in aug]


def solve_linear(A, b):
    n = len(b)
    invA = mat_inv_lower_or_general(A)
    return mat_vec(invA, b)


def compute_prim_sq(Sigma, mu_shift, parents_by_node):
    """Return exact squared PRiM scores and residual variances for any candidate DAG G on {0..p-1}."""
    p = len(Sigma)
    prim_sq = []
    res_vars = []
    absorbs = []
    for i in range(p):
        pa = parents_by_node[i]
        if not pa:
            omega = []
            res_var = Sigma[i][i]
            A_i = Fraction(0)
        else:
            k = len(pa)
            S_pp = [[Sigma[a][b] for b in pa] for a in pa]
            S_pi = [Sigma[a][i] for a in pa]
            omega = solve_linear(S_pp, S_pi)
            res_var = Sigma[i][i] - sum(omega[t] * S_pi[t] for t in range(k))
            A_i = sum(omega[t] * mu_shift[pa[t]] for t in range(k))
        diff = mu_shift[i] - A_i
        chk(res_var > 0, f"positive residual variance at node {i}")
        prim_sq.append((diff * diff) / res_var)
        res_vars.append(res_var)
        absorbs.append(A_i)
    return prim_sq, res_vars, absorbs


def main() -> None:
    # 1. Exact Example 2 (Squared Z-score fails while PRiM succeeds):
    # DAG: X1 -> X2 (B[1][0]=1), X1 -> X3 (B[2][0]=-2), X2 -> X3 (B[2][1]=2), D = diag(1,1,1)
    I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    B_ex2 = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(-2), Fraction(2), Fraction(0)],
    ]
    IB_ex2 = [[I3[i][j] - B_ex2[i][j] for j in range(3)] for i in range(3)]
    M_ex2 = mat_inv_lower_or_general(IB_ex2)  # (I - B)^{-1}
    Sigma_ex2 = mat_mul(M_ex2, mat_T(M_ex2))
    chk([Sigma_ex2[i][i] for i in range(3)] == [Fraction(1), Fraction(2), Fraction(5)], "Ex 2 exact marginal vars (1, 2, 5)")

    for d2 in [Fraction(1), Fraction(2), Fraction(-3, 2)]:
        delta = [Fraction(0), d2, Fraction(0)]
        S = mat_vec(M_ex2, delta)
        chk(S == [Fraction(0), d2, 2 * d2], "Ex 2 exact mean shift propagation S = (0, d2, 2*d2)")
        Z_sq = [(S[i] ** 2) / Sigma_ex2[i][i] for i in range(3)]
        chk(Z_sq[2] - Z_sq[1] == Fraction(3, 10) * (d2 ** 2), "Ex 2 exact Z_3^2 - Z_2^2 = 3/10 d_2^2 > 0 failure")
        chk(Z_sq[2] > Z_sq[1], "Z-score ranks downstream X3 strictly above root cause X2")
        psq, rvars, _ = compute_prim_sq(Sigma_ex2, S, {0: [], 1: [0], 2: [0, 1]})
        chk(rvars == [Fraction(1), Fraction(1), Fraction(1)], "Ex 2 residual std == 1")
        chk(psq == [Fraction(0), d2 ** 2, Fraction(0)], "Ex 2 PRiM isolates X2 cleanly")

    # 2. Exact Example 3 (Non-identifiability of multiple root causes when Non-Absorption fails):
    # Chain G*: X1 -> X2 -> X3, B_{21}=B_{32}=1, D = diag(1,1,1)
    B_ex3 = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
    ]
    IB_ex3 = [[I3[i][j] - B_ex3[i][j] for j in range(3)] for i in range(3)]
    M_ex3 = mat_inv_lower_or_general(IB_ex3)
    Sigma_ex3 = mat_mul(M_ex3, mat_T(M_ex3))
    # G* parents: 0:[], 1:[0], 2:[1]; Reversed chain G (Markov equivalent!): 0:[1], 1:[2], 2:[]
    S_abs = mat_vec(M_ex3, [Fraction(1), Fraction(1), Fraction(0)])
    psq_star, rv_star, _ = compute_prim_sq(Sigma_ex3, S_abs, {0: [], 1: [0], 2: [1]})
    psq_rev, rv_rev, _ = compute_prim_sq(Sigma_ex3, S_abs, {0: [1], 1: [2], 2: []})
    chk(rv_rev == [Fraction(1, 2), Fraction(2, 3), Fraction(3)], "Ex 3 exact reversed residual vars (1/2, 2/3, 3)")
    chk(rv_rev[0] * rv_rev[1] * rv_rev[2] == 1, "Cholesky determinant invariance == 1")
    chk(psq_star == [Fraction(1), Fraction(1), Fraction(0)], "Ex 3 true DAG support {X1, X2}")
    chk(psq_rev == [Fraction(0), Fraction(2, 3), Fraction(4, 3)], "Ex 3 reversed chain yields fake support {X2, X3} of size 2!")

    # 3. Non-Absorption restoration in SAME MEC {G*: 1->2->3, G_mid: 1<-2->3, G_rev: 1<-2<-3} when delta = (1, 2, 0) or generic:
    mec_dags = [
        {0: [], 1: [0], 2: [1]},   # X1 -> X2 -> X3 (true G*)
        {0: [1], 1: [], 2: [1]},   # X1 <- X2 -> X3
        {0: [1], 1: [2], 2: []},   # X1 <- X2 <- X3
    ]
    for delta_vec in [
        [Fraction(1), Fraction(2), Fraction(0)],
        [Fraction(3), Fraction(-1), Fraction(0)],
        [Fraction(2), Fraction(0), Fraction(5)],
    ]:
        S_v = mat_vec(M_ex3, delta_vec)
        supports = []
        for g in mec_dags:
            psq_g, _, _ = compute_prim_sq(Sigma_ex3, S_v, g)
            supp = tuple(i for i, v in enumerate(psq_g) if v != 0)
            supports.append((len(supp), supp))
        true_supp = tuple(i for i, v in enumerate(delta_vec) if v != 0)
        chk(supports[0][1] == true_supp, "true DAG always recovers exact root-cause set")
        # Check minimum cardinality strictly picks true root causes!
        min_len = min(sz for sz, _ in supports)
        min_supps = {sp for sz, sp in supports if sz == min_len}
        chk(min_supps == {true_supp}, f"unique minimum-cardinality MEC recovery under Non-Absorption: {min_supps}")

    digest_payload = f"2612.09795|rv_rev={rv_rev}|psq_rev={psq_rev}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={CHECKS}/{CHECKS}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
