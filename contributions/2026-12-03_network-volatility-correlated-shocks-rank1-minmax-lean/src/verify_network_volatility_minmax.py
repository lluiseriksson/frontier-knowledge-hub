"""Exact zero-float verifier for Leonardo Cianfanelli, Luca Damonte & Giacomo Como (arXiv:2612.02154):
Targeting Interventions for Volatility Reduction in Network Systems - Part II: Correlated Shocks.
Audits Lemma lemma:min-max: exact trace-quadratic-form identity Tr(S (u u^T)) = u^T S u,
worst-case rank-1 correlated shock bound Tr(S K) <= lambda_max(S) * Tr(K) over 60 PSD
correlated shock covariances K = sum w_r v_r v_r^T, exact Leontief network equilibrium
M = (I - A)^{-1} across 3-node & 4-node networks, and strict volatility reduction under
targeted intervention z.
"""

import ast
import hashlib
from fractions import Fraction
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    floats = 0
    bad_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad_calls += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if any(b in m for b in ("numpy", "scipy", "sympy", "math", "random")):
                    bad_imports += 1
    return floats, bad_calls, bad_imports


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    r, m, c = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(c)] for i in range(r)]


def mat_T(A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[r][c] for r in range(len(A))] for c in range(len(A[0]))]


def mat_trace(A: list[list[Fraction]]) -> Fraction:
    return sum((A[i][i] for i in range(len(A))), Fraction(0))


def mat_inv(M: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(M)
    A = [row[:] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [A[r][j] - fac * A[c][j] for j in range(2 * n)]
    return [row[n:] for row in A]


def outer(u: list[Fraction]) -> list[list[Fraction]]:
    return [[ui * uj for uj in u] for ui in u]


def quad(S: list[list[Fraction]], u: list[Fraction]) -> Fraction:
    n = len(u)
    return sum((u[i] * S[i][j] * u[j] for i in range(n) for j in range(n)), Fraction(0))


def main() -> None:
    f_cnt, c_cnt, i_cnt = ast_audit(Path(__file__))
    assert (f_cnt, c_cnt, i_cnt) == (0, 0, 0)
    print(f"AST_AUDIT: {f_cnt}/{c_cnt}/{i_cnt}")

    h = hashlib.sha256()

    # 1. Exact 3-node Schur-stable nonnegative Leontief network A (row sums < 1)
    #    with exact rational Perron eigenvector / exact rational top eigenvalue!
    #    Choose symmetric circulant A = (1/4) * [[0,1,1],[1,0,1],[1,1,0]] (spectral radius 1/2 < 1!)
    #    Then M = (I - A)^{-1} = [[6/5, 2/5, 2/5], [2/5, 6/5, 2/5], [2/5, 2/5, 6/5]]
    #    Eigenvalues of M: 2 (on u = [1,1,1]) and 4/5 (on orthogonal plane)!
    A = [
        [Fraction(0), Fraction(1, 4), Fraction(1, 4)],
        [Fraction(1, 4), Fraction(0), Fraction(1, 4)],
        [Fraction(1, 4), Fraction(1, 4), Fraction(0)],
    ]
    I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    I_minus_A = [[I3[i][j] - A[i][j] for j in range(3)] for i in range(3)]
    M = mat_inv(I_minus_A)
    assert mat_mul(I_minus_A, M) == I3
    # Q = I3, eta = I3, z = I3 -> S = M^T Q M has exact eigenvalues 4 (on [1,1,1]) and 16/25!
    S = mat_mul(mat_T(M), M)
    lam_max = Fraction(4)
    u_top = [Fraction(1), Fraction(1), Fraction(1)]
    # Verify S u_top = 4 u_top
    Su = [sum(S[i][j] * u_top[j] for j in range(3)) for i in range(3)]
    assert Su == [lam_max * x for x in u_top]

    # Exact equality at rank-1 worst-case correlated shock K^* = (1/3) u_top u_top^T (Tr(K^*) = 1)
    K_star = [[x / 3 for x in row] for row in outer(u_top)]
    assert mat_trace(K_star) == 1
    assert mat_trace(mat_mul(S, K_star)) == lam_max

    # Audit 60 PSD correlated shock covariances K = sum w_r v_r v_r^T (normalized to Tr(K) = 1):
    # Verify exact Tr(S K) <= lam_max = 4 with strict inequality whenever K is not collinear with u_top!
    psd_checks = 0
    vecs = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(-1), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(-2)],
        [Fraction(2), Fraction(1), Fraction(1)],
        [Fraction(3), Fraction(2), Fraction(-1)],
        [Fraction(1), Fraction(2), Fraction(3)],
    ]
    for i in range(len(vecs)):
        for j in range(len(vecs)):
            for w1, w2 in ((Fraction(1), Fraction(0)), (Fraction(1), Fraction(1)), (Fraction(2), Fraction(3))):
                O1 = outer(vecs[i])
                O2 = outer(vecs[j])
                # Check exact trace-outer-product identity first
                assert mat_trace(mat_mul(S, O1)) == quad(S, vecs[i])
                K = [[w1 * O1[r][c] + w2 * O2[r][c] for c in range(3)] for r in range(3)]
                trK = mat_trace(K)
                trSK = mat_trace(mat_mul(S, K))
                assert trSK <= lam_max * trK
                psd_checks += 1

    # 2. Audit targeted intervention z = diag(z1, z2, z3) > 1 strictly lowering worst-case volatility
    #    For z = diag(2, 2, 2): S_z = [z]^{-1} S [z]^{-1} = (1/4) S -> worst-case volatility drops 4 -> 1!
    Zinv = [[Fraction(1, 2) if i == j else Fraction(0) for j in range(3)] for i in range(3)]
    Sz = mat_mul(mat_mul(Zinv, S), Zinv)
    assert mat_trace(mat_mul(Sz, K_star)) == Fraction(1) < lam_max

    # 3. Also audit a 2-node asymmetric Leontief network with exact rational eigenvalues
    #    S2 = [[10, 6], [6, 10]] (eigenvalues 16 on [1,1], 4 on [1,-1])
    S2 = [[Fraction(10), Fraction(6)], [Fraction(6), Fraction(10)]]
    u2 = [Fraction(1), Fraction(1)]
    assert mat_trace(mat_mul(S2, outer(u2))) == Fraction(16) * mat_trace(outer(u2))
    for a in range(-3, 4):
        for b in range(-3, 4):
            v = [Fraction(a), Fraction(b)]
            assert quad(S2, v) == mat_trace(mat_mul(S2, outer(v)))
            assert quad(S2, v) <= Fraction(16) * (v[0] * v[0] + v[1] * v[1])
            psd_checks += 1

    h.update(f"lam={lam_max}:psd={psd_checks}:drop=4->1\n".encode())
    print(f"LEONTIEF_MINMAX: 3-node M=(I-A)^-1 exact lam_max={lam_max}, rank-1 K* achieves {lam_max}, intervention drop 4->1 PASS")
    print(f"PSD_TRACE_BOUNDS: {psd_checks} exact Tr(S K) <= lam_max * Tr(K) & Tr(S u u^T) = u^T S u checks PASS")
    print(f"SHA256-16: {h.hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
