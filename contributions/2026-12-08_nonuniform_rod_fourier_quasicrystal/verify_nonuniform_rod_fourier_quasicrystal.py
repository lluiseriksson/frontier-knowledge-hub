#!/usr/bin/env python3
"""Exact zero-float rational verifier for arXiv:2612.06819 (Non-Uniform Rod Fourier Quasicrystal)."""
from fractions import Fraction
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


def det_mat(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0]*M[1][1] - M[0][1]*M[1][0]
    # Gaussian elimination over Q
    A = [row[:] for row in M]
    det = Fraction(1)
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            fac = A[r][col] / pv
            for c in range(col, n):
                A[r][c] -= fac * A[col][c]
    return det


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def secular_F_runs(r_list, zetas):
    """Exact Lemma lem:secular_poly formula eq:F_explicit:
    r_list = [r_0, r_1, ..., r_N] with r_0=1, r_N=-1."""
    N = len(zetas)
    tot = Fraction(0)
    for mask in range(1 << N):
        # Find maximal consecutive 1-runs [a, b] with 1-based indices (0-based i in 0..N-1)
        coef = Fraction(1)
        i = 0
        while i < N:
            if (mask >> i) & 1:
                a = i + 1
                j = i
                while j + 1 < N and ((mask >> (j + 1)) & 1):
                    j += 1
                b = j + 1
                coef *= r_list[a - 1] * r_list[b]
                i = j + 1
            else:
                i += 1
        mon = Fraction(1)
        for i in range(N):
            if (mask >> i) & 1:
                mon *= zetas[i]
        tot += coef * mon
    return tot


# 1. Reflection / transmission algebra for arbitrary positive step weights w_1..w_N (eq:r_t, eq:sigma_j)
#    Use rational weights whose t_j = 2*sqrt(w_j*w_{j+1})/(w_j+w_{j+1}) is rational (take w_j = u_j^2!)
weight_tuples = [
    [1, 4],
    [1, 9, 4],
    [4, 1, 9, 16],
    [1, 4, 16, 9],
]
for u_tuple in weight_tuples:
    w = [u * u for u in u_tuple]
    N = len(w)
    r = [Fraction(1)]
    t = [Fraction(0)]
    for j in range(N - 1):
        rj = Fraction(w[j] - w[j + 1], w[j] + w[j + 1])
        tj = Fraction(2 * u_tuple[j] * u_tuple[j + 1], w[j] + w[j + 1])
        r.append(rj)
        t.append(tj)
        ok(rj**2 + tj**2 == 1, "unitarity r_j^2 + t_j^2 == 1")
        # Check orthogonal 2x2 sigma_j satisfies sigma_j^2 = I_2 and det(sigma_j) = -1
        sig = [[rj, tj], [tj, -rj]]
        sig2 = mat_mul(sig, sig)
        ok(sig2 == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]], "sigma_j^2 == I_2")
        ok(rj * (-rj) - tj * tj == -1, "det(sigma_j) == -1")
    r.append(Fraction(-1))  # r_N = -1

    # Assemble full 2N x 2N bond scattering matrix S over Q
    # Bonds ordered: 0..N-1 are 1^+..N^+; N..2N-1 are 1^-..N^- (or paired: 2*j -> j^+, 2*j+1 -> j^-)
    # Edge j^+ starts at x_j-1 and ends at x_j; edge j^- starts at x_j and ends at x_j-1.
    # Scattering at x_j (interior 1<=j<=N-1):
    #   arriving j^+ scatters into (j+1)^+ with t_j, and into j^- with r_j
    #   arriving (j+1)^- scatters into j^- with t_j, and into (j+1)^+ with -r_j
    # At x_0: 1^- arrives, reflects into 1^+ with -1 (= -r_0)
    # At x_N: N^+ arrives, reflects into N^- with -1 (= r_N)
    S = [[Fraction(0) for _ in range(2 * N)] for _ in range(2 * N)]
    # Helper indices: plus(j) = 2*j, minus(j) = 2*j + 1 for j=0..N-1 (representing segment j+1)
    S[0][1] = Fraction(-1)             # 1^- -> 1^+
    S[2 * (N - 1) + 1][2 * (N - 1)] = Fraction(-1)  # N^+ -> N^-
    for j in range(1, N):  # interior vertex between seg j (idx j-1) and seg j+1 (idx j), r[j], t[j]
        p_L, m_L = 2 * (j - 1), 2 * (j - 1) + 1
        p_R, m_R = 2 * j, 2 * j + 1
        S[p_R][p_L] = t[j]
        S[m_L][p_L] = r[j]
        S[m_L][m_R] = t[j]
        S[p_R][m_R] = -r[j]

    # Check S is orthogonal (S^T * S == I_{2N}) and compute det(S)
    ST = [[S[c][row] for c in range(2 * N)] for row in range(2 * N)]
    ST_S = mat_mul(ST, S)
    I2N = [[Fraction(1) if a == b else Fraction(0) for b in range(2 * N)] for a in range(2 * N)]
    ok(ST_S == I2N, f"bond matrix S orthogonal for N={N}")
    dS = det_mat(S)
    ok(dS in (-1, 1), "det(S) in +-1")

    # Compare det(I - Z*S) vs Lemma lem:secular_poly eq:F_explicit at diverse rational vectors zeta!
    zeta_trials = [
        [Fraction(j + 2, 5) for j in range(N)],
        [Fraction(3, 4) if j % 2 == 0 else Fraction(-2, 3) for j in range(N)],
        [Fraction(0)] * N,
        [Fraction(1)] * N,
    ]
    for z_vec in zeta_trials:
        # Take z_{j^+} = z_j, z_{j^-} = 1 so z_{j^+}*z_{j^-} = z_j
        M = [[Fraction(0) for _ in range(2 * N)] for _ in range(2 * N)]
        for row in range(2 * N):
            seg = row // 2
            z_b = z_vec[seg] if (row % 2 == 0) else Fraction(1)
            for col in range(2 * N):
                M[row][col] = (Fraction(1) if row == col else Fraction(0)) - z_b * S[row][col]
        d_mat = det_mat(M)
        f_exp = secular_F_runs(r, z_vec)
        ok(d_mat == f_exp, f"EXACT det(I-ZS) == F(zeta) for N={N}, z={z_vec}")

    # Check eq:F_N2 exact formula when N=2
    if N == 2:
        z1, z2 = Fraction(2, 3), Fraction(5, 7)
        f_explicit_N2 = 1 + r[1] * z1 - r[1] * z2 - z1 * z2
        ok(secular_F_runs(r, [z1, z2]) == f_explicit_N2, "eq:F_N2 exact match")

    # Check self-reciprocity Lemma lem:LeeYang eq:self_reciprocal:
    # F(z_1^{-1}, ..., z_N^{-1}) * prod(z_j) == det(S) * F(z_1, ..., z_N)!
    z_inv_test = [Fraction(2 + j, 3 + j) for j in range(N)]
    z_recip = [Fraction(1) / val for val in z_inv_test]
    prod_z = Fraction(1)
    for val in z_inv_test:
        prod_z *= val
    ok(secular_F_runs(r, z_recip) * prod_z == dS * secular_F_runs(r, z_inv_test),
       f"exact self-reciprocity eq:self_reciprocal for N={N}")

# 2. Check run-decomposition identity (Lem 4.2 proof): sum over splits of [a,b] equals 1!
#    For any run length L >= 1, sum over subsets C of {a..b-1} of prod_{j in C} r_j^2 * prod_{j not in C} t_j^2 == 1
r_ex = [Fraction(3, 5), Fraction(5, 13), Fraction(-8, 17)]
t2_ex = [1 - val**2 for val in r_ex]
for length in range(1, 4):
    total_wt = Fraction(0)
    for mask in range(1 << length):
        wt = Fraction(1)
        for j in range(length):
            wt *= (r_ex[j]**2 if ((mask >> j) & 1) else t2_ex[j])
        total_wt += wt
    ok(total_wt == 1, f"pseudo-orbit cut/transmit partition = 1 for length {length}")

cert_payload = json.dumps({
    "arxiv": "2612.06819",
    "checks": checks,
    "module": "NonuniformRodFourierQuasicrystal",
    "slug": "nonuniform_rod_fourier_quasicrystal",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
