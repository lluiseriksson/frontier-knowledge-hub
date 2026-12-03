r"""Exact zero-float verifier for Beyond Fisher Information:
explicit polynomial Gaussian-experiment pair g_1(t) = (2t, 2t^3, 0, 0) vs g_2(t) = (2(t-t^3), 2t^2, t^2, t^2)
having IDENTICAL Fisher information I_1(t) = I_2(t) = 4 + 36 t^4 at EVERY t, while g_1 is globally
identifying (||g_1(t1)-g_1(t2)||^2 >= 4(t1-t2)^2) and g_2 collides globally at g_2(+1) = g_2(-1)!

Original paper: Mojtaba Soltanalian (arXiv:2612.02099),
"Beyond Fisher Information: The Geometry of Computational Recoverability".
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


def g1(t: int) -> tuple[int, int, int, int]:
    return (2 * t, 2 * t**3, 0, 0)


def g1_prime(t: int) -> tuple[int, int, int, int]:
    return (2, 6 * t**2, 0, 0)


def g2(t: int) -> tuple[int, int, int, int]:
    return (2 * (t - t**3), 2 * t**2, t**2, t**2)


def g2_prime(t: int) -> tuple[int, int, int, int]:
    return (2 * (1 - 3 * t**2), 4 * t, 2 * t, 2 * t)


def norm_sq(v: tuple[int, int, int, int]) -> int:
    return sum(x * x for x in v)


def dist_sq(u: tuple[int, int, int, int], v: tuple[int, int, int, int]) -> int:
    return sum((a - b) ** 2 for a, b in zip(u, v))


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Verify IDENTICAL Fisher information I_1(t) == I_2(t) == 4 + 36 t^4 across t = -50..50
    fisher_checks = 0
    for t in range(-50, 51):
        I1 = norm_sq(g1_prime(t))
        I2 = norm_sq(g2_prime(t))
        assert I1 == I2 == 4 + 36 * t**4
        fisher_checks += 1

    # 2. Verify global identifiability lower bound on g_1 across all pairs (t1, t2) in [-15, 15]^2:
    #    ||g_1(t1) - g_1(t2)||^2 >= 4 * (t1 - t2)^2
    id_checks = 0
    for t1 in range(-15, 16):
        for t2 in range(-15, 16):
            d1 = dist_sq(g1(t1), g1(t2))
            assert d1 >= 4 * (t1 - t2) ** 2
            assert (d1 == 0) == (t1 == t2)
            id_checks += 1

    # 3. Verify complete global non-identifiability collision on g_2 at t = +1 vs t = -1!
    assert g2(1) == g2(-1) == (0, 2, 1, 1)
    assert dist_sq(g2(1), g2(-1)) == 0
    assert dist_sq(g1(1), g1(-1)) == 32  # While g_1 separates +1 and -1 by squared distance 32!

    payload = f"fisher={fisher_checks}|id={id_checks}|d1_pm1={dist_sq(g1(1), g1(-1))}|d2_pm1={dist_sq(g2(1), g2(-1))}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"BEYOND_FISHER_AUDIT: {fisher_checks} exact I_1(t)=I_2(t)=4+36t^4 checks, {id_checks} g_1 global-identifiability checks & g_2(+1)=g_2(-1) collision PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
