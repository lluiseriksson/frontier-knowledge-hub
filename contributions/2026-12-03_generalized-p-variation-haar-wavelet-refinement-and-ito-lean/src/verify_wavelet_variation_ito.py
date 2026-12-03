r"""Exact zero-float verifier for generalized quadratic variation along refining dyadic partitions,
exact Haar-wavelet refinement identity 2 * QV_{j+1} = QV_j + sum(d_{j,k}^2),
and exact partition-independent discrete pathwise Ito formula for x^2.

Original paper: Purba Das & Celine Esser (arXiv:2612.01560),
"Generalized p-th variation and wavelets".
Author (Verification): Lluis Eriksson (editor@airr.science), MIT License.
"""

import ast
import hashlib
import pathlib
from fractions import Fraction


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


def qv(path: list[int]) -> int:
    return sum((path[i + 1] - path[i]) ** 2 for i in range(len(path) - 1))


def ito_integral(path: list[int]) -> int:
    return sum(path[i] * (path[i + 1] - path[i]) for i in range(len(path) - 1))


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Exact multiscale dyadic Haar-wavelet refinement identity on 5 levels (33 points = 2^5 + 1):
    #    At every refinement j -> j+1:
    #      2 * QV_{j+1}(f) = QV_j(f) + sum_k (2*f(mid_k) - f(left_k) - f(right_k))^2
    #    Hence QV_J(f) = 2^{-J} QV_0(f) + sum_{j=0}^{J-1} 2^{-(J-j)} D_j(f)!
    refine_checks = 0
    ito_checks = 0
    for seed in range(1, 25):
        # Deterministic integer path of length 33
        path = [((seed * (k * k + 3 * k + 1) + 7 * k) % 19) - 9 for k in range(33)]
        levels = [path[:: 2 ** (5 - j)] for j in range(6)]
        assert len(levels[0]) == 2 and len(levels[5]) == 33

        detail_sqs = []
        for j in range(5):
            coarse = levels[j]
            fine = levels[j + 1]
            d_sq = sum((2 * fine[2 * k + 1] - fine[2 * k] - fine[2 * k + 2]) ** 2 for k in range(len(coarse) - 1))
            assert 2 * qv(fine) == qv(coarse) + d_sq
            detail_sqs.append(d_sq)
            refine_checks += 1

        # Exact closed-form multiscale telescoping sum across all 5 dyadic scales in exact Fraction
        rhs = Fraction(qv(levels[0]), 2**5) + sum(
            Fraction(detail_sqs[j], 2 ** (5 - j)) for j in range(5)
        )
        assert Fraction(qv(levels[5]), 1) == rhs

        # 2. Exact pathwise discrete Ito formula on EVERY partition level j=0..5:
        #    X_T^2 - X_0^2 = 2 * sum X_k (X_{k+1} - X_k) + QV(X)
        for lvl in levels:
            assert lvl[-1] ** 2 - lvl[0] ** 2 == 2 * ito_integral(lvl) + qv(lvl)
            ito_checks += 1

    payload = f"refine={refine_checks}|ito={ito_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"WAVELET_VARIATION_ITO_AUDIT: {refine_checks} dyadic Haar-wavelet QV refinement & multiscale telescoping checks + {ito_checks} pathwise Ito checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
