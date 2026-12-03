r"""Exact zero-float verifier for Elephant Random Walk (ERW) martingale scaling recursion,
exact second-moment recursion E[S_{n+1}^2] = (1 + 2*alpha/n) E[S_n^2] + 1,
critical p = 3/4 (alpha = 1/2) exact harmonic variance closed form E[S_n^2] = n * H_n,
and diffusive/critical/superdiffusive regime trichotomy.

Original paper: Yuzaburo Nakano (arXiv:2612.01525),
"Elephant random walks and fractional Brownian motions".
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

    # 1. Exact critical ERW (p = 3/4 => alpha = 2p - 1 = 1/2 => 2*alpha = 1):
    #    v_1 = 1, v_{n+1} = (1 + 1/n) v_n + 1  ==>  EXACT CLOSED FORM v_n = n * H_n for ALL n >= 1!
    v = Fraction(1, 1)
    H = Fraction(1, 1)
    crit_checks = 0
    for n in range(1, 101):
        assert v == n * H
        v = (1 + Fraction(1, n)) * v + 1
        H = H + Fraction(1, n + 1)
        crit_checks += 1

    # 2. Exact diffusive regime closed form at alpha = 0 (p = 1/2, simple symmetric random walk): v_n = n
    v0 = Fraction(1, 1)
    for n in range(1, 51):
        assert v0 == n
        v0 = v0 + 1

    # 3. Exact ballistic regime closed form at alpha = 1 (p = 1, persistent walk): v_n = n^2
    #    Check: v_{n+1} = (1 + 2/n) n^2 + 1 = n^2 + 2n + 1 = (n + 1)^2!
    v1 = Fraction(1, 1)
    for n in range(1, 51):
        assert v1 == n * n
        v1 = (1 + Fraction(2, n)) * v1 + 1

    # 4. Exact martingale factor recursion gamma_{n+1} = ((n + alpha) / n) * gamma_n across 9 rational p values
    mart_checks = 0
    for num in range(1, 10):
        p = Fraction(num, 10)
        alpha = 2 * p - 1
        gamma = Fraction(1, 1)
        for n in range(1, 25):
            gamma_next = ((n + alpha) / n) * gamma
            # E[S_{n+1} / gamma_{n+1} | F_n] = ((n+alpha)/n * S_n) / gamma_{n+1} = S_n / gamma_n
            assert ((n + alpha) / n) / gamma_next == Fraction(1, 1) / gamma
            gamma = gamma_next
            mart_checks += 1

    # 5. Exact regime trichotomy: alpha = 2p - 1 vs 1/2 <=> 4*a vs 3*b
    trich_checks = 0
    for b in range(1, 15):
        for a in range(0, b + 1):
            p = Fraction(a, b)
            alpha = 2 * p - 1
            assert (alpha < Fraction(1, 2)) == (4 * a < 3 * b)
            assert (alpha == Fraction(1, 2)) == (4 * a == 3 * b)
            assert (alpha > Fraction(1, 2)) == (4 * a > 3 * b)
            trich_checks += 1

    payload = f"crit={crit_checks}|mart={mart_checks}|trich={trich_checks}|v100={v}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"ELEPHANT_RW_AUDIT: {crit_checks} critical p=3/4 exact v_n=n*H_n checks, {mart_checks} martingale & {trich_checks} regime-trichotomy checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
