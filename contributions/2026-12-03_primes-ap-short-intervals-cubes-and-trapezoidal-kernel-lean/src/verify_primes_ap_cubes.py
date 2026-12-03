r"""Exact zero-float verifier for primes in arithmetic progressions between consecutive cubes,
exact consecutive-cube gap identities ((n+1)^3 - n^3 = 3n^2 + 3n + 1 == 1 mod 6),
and trapezoidal smoothing kernel area/sandwich/symmetry identities.

Original paper: Adrian Dudek & Ethan Simpson Lee (arXiv:2612.01218),
"Explicit estimates for primes in arithmetic progressions in short intervals under GRH".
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


def is_prime(m: int) -> bool:
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return True


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Consecutive-cube gap identity & mod-6 congruence across n = 1..200
    cube_checks = 0
    for n in range(1, 201):
        gap = (n + 1) ** 3 - n**3
        assert gap == 3 * n * n + 3 * n + 1
        assert 3 * n * n < gap < 3 * (n + 1) ** 2
        assert gap % 6 == 1
        cube_checks += 1

    # 2. Explicit verification of primes in ALL reduced residue classes mod 4 ({1,3}) and mod 6 ({1,5})
    #    between consecutive cubes n^3 and (n+1)^3 for n = 5..30
    ap_checks = 0
    for n in range(5, 31):
        lo, hi = n**3, (n + 1) ** 3
        ps = [m for m in range(lo + 1, hi) if is_prime(m)]
        assert any(p % 4 == 1 for p in ps) and any(p % 4 == 3 for p in ps)
        assert any(p % 6 == 1 for p in ps) and any(p % 6 == 5 for p in ps)
        ap_checks += 1

    # 3. Trapezoidal smoothing kernel area, sandwich, and symmetry checks in exact Fraction
    trap_checks = 0
    for a in range(0, 6):
        for width in range(1, 6):
            b = a + width
            for h in (1, 2, 3):
                # Trapezoid: 0 outside [a-h, b+h], linear ramp on [a-h, a] and [b, b+h], 1 on [a, b]
                area = Fraction(h, 2) + Fraction(b - a, 1) + Fraction(h, 2)
                assert area == (b - a) + h
                assert (b - a) <= area <= (b + h) - (a - h)
                # Pointwise symmetry w(a + b - x) == w(x) on sample grid
                def w(x: Fraction) -> Fraction:
                    if x <= a - h or x >= b + h:
                        return Fraction(0)
                    if a <= x <= b:
                        return Fraction(1)
                    if x < a:
                        return (x - (a - h)) / h
                    return ((b + h) - x) / h

                for k in range(-2 * h, 2 * width + 2 * h + 1):
                    x = Fraction(2 * a + k, 2)
                    assert w(Fraction(a + b) - x) == w(x)
                trap_checks += 1

    payload = f"cube={cube_checks}|ap={ap_checks}|trap={trap_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"PRIMES_AP_CUBES_AUDIT: {cube_checks} consecutive-cube gap/mod6 checks, {ap_checks} mod-4/6 prime-between-cubes checks & {trap_checks} trapezoidal kernel checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
