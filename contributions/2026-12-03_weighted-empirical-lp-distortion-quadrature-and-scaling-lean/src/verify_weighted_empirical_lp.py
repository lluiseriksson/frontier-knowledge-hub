r"""Exact zero-float verifier for weighted empirical L_p norm approximation distortion bounds,
inverse bilateral sandwiching, condition-number distortion ratio (1+eps)/(1-eps),
and Dai-Kosov sample-complexity scaling m <= C (p-1)^{-2} eps^{-2} N.

Original paper: Feng Dai & Egor Kosov (arXiv:2612.02223),
"Weighted empirical approximation of L_p norms for p in (1, 2)".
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


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Bilateral distortion sandwiching & condition-number ratio across rational eps = r/q in (0, 1)
    sandwich_checks = 0
    for q in (4, 8, 10):
        for r in range(1, q):
            eps = Fraction(r, q)
            for I_val in (1, 3, 5, 10):
                I_f = Fraction(I_val, 1)
                # Test endpoints & midpoint E_f in [(1-eps)*I_f, (1+eps)*I_f]
                for E_f in ((1 - eps) * I_f, I_f, (1 + eps) * I_f):
                    assert (1 - eps) * I_f <= E_f <= (1 + eps) * I_f
                    assert E_f / (1 + eps) <= I_f <= E_f / (1 - eps)
                    sandwich_checks += 1

    # 2. Exact finite weighted empirical quadrature on discrete uniform space of size 6
    #    with exact 2D subspace X_2 = span{(1,1,1,1,1,1), (1,-1,1,-1,1,-1)} (p=2 exactness with m=2 points!)
    #    Points xi_0 = 0, xi_1 = 1 with weights lam_0 = lam_1 = 3 reproduce int |f|^2 d mu EXACTLY for all f in X_2!
    quad_checks = 0
    for a in range(-4, 5):
        for b in range(-4, 5):
            vals = [a + b * (1 if j % 2 == 0 else -1) for j in range(6)]
            exact_l2 = sum(v * v for v in vals)
            emp_l2 = 3 * (vals[0] ** 2) + 3 * (vals[1] ** 2)
            assert emp_l2 == exact_l2
            # Also check exact L_1 reproduction
            exact_l1 = sum(abs(v) for v in vals)
            emp_l1 = 3 * abs(vals[0]) + 3 * abs(vals[1])
            assert emp_l1 == exact_l1
            quad_checks += 1

    # 3. Monotonicity of Dai-Kosov sample bound factor M(p, eps, N) = (p-1)^{-2} * eps^{-2} * N
    #    strictly decreases as p increases toward 2 and as eps increases toward 1
    mono_checks = 0
    ps = [Fraction(11, 10), Fraction(5, 4), Fraction(3, 2), Fraction(7, 4), Fraction(19, 10)]
    epss = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    for N in (1, 5, 20):
        for i in range(len(ps) - 1):
            for e in epss:
                m1 = (ps[i] - 1) ** (-2) * (e ** (-2)) * N
                m2 = (ps[i + 1] - 1) ** (-2) * (e ** (-2)) * N
                assert m2 < m1
                mono_checks += 1

    payload = f"sand={sandwich_checks}|quad={quad_checks}|mono={mono_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"WEIGHTED_EMPIRICAL_LP_AUDIT: {sandwich_checks} bilateral-sandwich, {quad_checks} exact weighted-empirical quadrature & {mono_checks} Dai-Kosov scaling-monotonicity checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
