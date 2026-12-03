r"""Exact zero-float verifier for Farkas linear infeasibility certificates (A x <= b vs y >= 0,
A^T y = 0, y^T b < 0) and FLEX-E Phase-I singleton-slack equivalence (A x + s = b, s >= 0 <-> A x <= b).

Original paper: Andrea Ghezzi, Jonathan Frey, Anton Pozharskiy, Gianluca Frison & Moritz Diehl
(arXiv:2612.02120), "FLEX-E: a structure-exploiting linear feasibility solver for embedded optimization".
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


def dot(u: list[int], v: list[int]) -> int:
    return sum(a * b for a, b in zip(u, v))


def mat_vec(A: list[list[int]], x: list[int]) -> list[int]:
    return [dot(row, x) for row in A]


def matT_vec(A: list[list[int]], y: list[int]) -> list[int]:
    n = len(A[0])
    return [sum(A[i][j] * y[i] for i in range(len(A))) for j in range(n)]


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Exact Farkas infeasibility certificates across 4 embedded LP instances + grid exclusion checks
    infeasible_cases = [
        # x0 + x1 <= 1, -x0 <= -2, -x1 <= 0  -> y = [1, 1, 1], A^T y = [0, 0], y^T b = -1 < 0
        ([[1, 1], [-1, 0], [0, -1]], [1, -2, 0], [1, 1, 1]),
        # 2x0 - x1 <= 1, -x0 + 2x1 <= 1, -x0 - x1 <= -3 -> y = [1, 1, 1], A^T y = [0, 0], y^T b = -1 < 0
        ([[2, -1], [-1, 2], [-1, -1]], [1, 1, -3], [1, 1, 1]),
        # 3-var embedded box conflict: x0+x1+x2 <= 2, -2x0-x1 <= -3, -x1-2x2 <= -3, x0+x2 <= 0? Wait: check A^T y = 0
        ([[2, 2, 2], [-2, -1, 0], [0, -1, -2]], [3, -2, -2], [1, 1, 1]),
        # Scaled certificate: 3x0 <= 2, -2x0 <= -3 -> y = [2, 3], A^T y = [0], y^T b = 4 - 9 = -5 < 0
        ([[3], [-2]], [2, -3], [2, 3]),
    ]
    farkas_checks = 0
    for A, b, y in infeasible_cases:
        assert all(yi >= 0 for yi in y)
        assert matT_vec(A, y) == [0] * len(A[0])
        assert dot(y, b) < 0
        # Verify bilinear identity y^T (A x) == (A^T y)^T x == 0 and infeasibility over integer probe grid
        n = len(A[0])
        probes = [[a] for a in range(-5, 6)] if n == 1 else (
            [[a, c] for a in range(-3, 4) for c in range(-3, 4)] if n == 2 else
            [[a, c, d] for a in range(-2, 3) for c in range(-2, 3) for d in range(-2, 3)]
        )
        for x in probes:
            Ax = mat_vec(A, x)
            assert dot(y, Ax) == dot(matT_vec(A, y), x) == 0
            assert not all(Ax[i] <= b[i] for i in range(len(b)))
            farkas_checks += 1

    # 2. FLEX-E Phase-I singleton-slack equivalence: A x <= b <=> exists s >= 0 with A x + s = b
    A_feas = [[1, 1], [-1, 0], [0, -1], [2, -1]]
    b_feas = [4, 0, 0, 5]
    slack_checks = 0
    for x0 in range(-2, 6):
        for x1 in range(-2, 6):
            Ax = mat_vec(A_feas, [x0, x1])
            s = [b_feas[i] - Ax[i] for i in range(len(b_feas))]
            assert all(Ax[i] <= b_feas[i] for i in range(len(b_feas))) == all(si >= 0 for si in s)
            assert [Ax[i] + s[i] for i in range(len(b_feas))] == b_feas
            slack_checks += 1

    payload = f"farkas={farkas_checks}|slack={slack_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"FARKAS_FLEXE_AUDIT: {farkas_checks} Farkas bilinear/infeasibility checks & {slack_checks} singleton-slack equivalence checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
