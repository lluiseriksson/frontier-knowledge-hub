r"""Exact zero-float verifier for Locally Purified Density Operators (LPDOs) rho = X X^T:
exact PSD guarantee <v, rho v> = ||X^T v||^2 >= 0, trace = ||X||_F^2,
and auxiliary orthogonal/Givens/Cayley gauge invariance (X Q)(X Q)^T = c * (X X^T).

Original paper: Yilun Yang, Runze Chi, Hao-En Li & Lin Lin (arXiv:2612.01220),
"Gauged optimization of locally purified density operators".
Author (Verification): Lluis Eriksson (editor@airr.science), MIT License.
"""

import ast
import hashlib
import pathlib


def self_ast_audit() -> tuple[int, int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fcalls = sum(
        1
        for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    mimps = sum(
        1
        for n in ast.walk(tree)
        if (isinstance(n, ast.Import) and any(a.name in ("math", "cmath", "numpy", "scipy", "mpmath") for a in n.names))
        or (isinstance(n, ast.ImportFrom) and n.module in ("math", "cmath", "numpy", "scipy", "mpmath"))
    )
    return floats, fcalls, mimps


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def mat_T(A: list[list[int]]) -> list[list[int]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Exact PSD, symmetry, trace = Frobenius^2, and 2x2 Givens auxiliary gauge invariance (X Q)(X Q)^T = (p^2+q^2) X X^T
    X_samples = [
        [[1, -2], [3, 1], [0, 4]],
        [[2, 1], [-1, 3], [4, -2]],
        [[-3, 2], [1, -1], [2, 5]],
        [[1, 0], [0, 1], [1, 1]],
    ]
    gauges = [(p, q) for p in (-3, -1, 1, 2, 4) for q in (-2, 0, 1, 3) if p * p + q * q > 0]

    psd_checks = 0
    gauge_checks = 0
    for X in X_samples:
        rho = mat_mul(X, mat_T(X))
        n = len(X)
        # Symmetry & trace = ||X||_F^2
        for i in range(n):
            for j in range(n):
                assert rho[i][j] == rho[j][i]
        tr = sum(rho[i][i] for i in range(n))
        frob2 = sum(x * x for row in X for x in row)
        assert tr == frob2 >= 0
        # PSD check across 27 probe vectors v in {-1, 0, 1}^3
        for v0 in (-1, 0, 1):
            for v1 in (-1, 0, 1):
                for v2 in (-1, 0, 1):
                    v = [v0, v1, v2]
                    quad = sum(v[i] * rho[i][j] * v[j] for i in range(n) for j in range(n))
                    # ||X^T v||^2
                    xtv = [sum(X[i][a] * v[i] for i in range(n)) for a in range(2)]
                    assert quad == sum(y * y for y in xtv) >= 0
                    psd_checks += 1
        # Auxiliary 2x2 Givens gauge invariance
        for p, q in gauges:
            Q = [[p, -q], [q, p]]
            c = p * p + q * q
            XQ = mat_mul(X, Q)
            rho_g = mat_mul(XQ, mat_T(XQ))
            assert rho_g == [[c * rho[i][j] for j in range(n)] for i in range(n)]
            gauge_checks += 1

    # 2. 3x3 Cayley auxiliary gauge invariance (X M)(X M)^T = (1+a^2+b^2+c^2)^2 X X^T
    cayley_checks = 0
    X3 = [[1, -1, 2], [0, 3, -2], [2, 1, 1]]
    rho3 = mat_mul(X3, mat_T(X3))
    for a in (-1, 0, 1, 2):
        for b in (-1, 0, 1):
            for c in (0, 1, 2):
                s = 1 + a * a + b * b + c * c
                M = [
                    [1 + a * a - b * b - c * c, 2 * (a * b - c), 2 * (a * c + b)],
                    [2 * (a * b + c), 1 - a * a + b * b - c * c, 2 * (b * c - a)],
                    [2 * (a * c - b), 2 * (b * c + a), 1 - a * a - b * b + c * c],
                ]
                XM = mat_mul(X3, M)
                rho3_g = mat_mul(XM, mat_T(XM))
                assert rho3_g == [[s * s * rho3[i][j] for j in range(3)] for i in range(3)]
                cayley_checks += 1

    payload = f"psd={psd_checks}|gauge2={gauge_checks}|cayley3={cayley_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"LPDO_GAUGE_AUDIT: {psd_checks} PSD/trace checks, {gauge_checks} 2x2 Givens & {cayley_checks} 3x3 Cayley auxiliary gauge invariance checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
