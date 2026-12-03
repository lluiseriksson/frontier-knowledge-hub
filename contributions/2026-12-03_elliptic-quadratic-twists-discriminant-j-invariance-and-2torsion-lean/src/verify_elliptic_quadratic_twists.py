r"""Exact zero-float verifier for elliptic curve quadratic twists E_D: y^2 = x^3 + D^2 A x + D^3 B,
discriminant scaling Delta(E_D) = D^6 Delta(E), j-invariant invariance, square-twist isomorphism,
and rational 2-torsion persistence across all twists D.

Original paper: Seokhyun Choi (arXiv:2612.01601),
"Moments of the number of integral points on quadratic twists of elliptic curves".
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


def disc(A: int, B: int) -> int:
    return -16 * (4 * A**3 + 27 * B**2)


def c4(A: int) -> int:
    return -48 * A


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    twist_checks = 0
    comp_checks = 0
    torsion_checks = 0
    iso_checks = 0

    # 1. Discriminant scaling & exact j-invariant invariance over nonsingular curves (A, B) and twists D
    for A in range(-5, 6):
        for B in range(-5, 6):
            d0 = disc(A, B)
            if d0 == 0:
                continue
            j0 = Fraction(c4(A) ** 3, d0)
            for D in (-5, -3, -2, -1, 1, 2, 3, 5, 7):
                Ad = D * D * A
                Bd = D * D * D * B
                dd = disc(Ad, Bd)
                assert dd == (D**6) * d0
                assert Fraction(c4(Ad) ** 3, dd) == j0
                twist_checks += 1

    # 2. Twist composition law E_{D1}_{D2} = E_{D1*D2}
    for A in (-3, -1, 2, 5):
        for B in (-4, 1, 3):
            for D1 in (-3, -2, 2, 5):
                for D2 in (-5, -1, 3, 7):
                    A1, B1 = D1**2 * A, D1**3 * B
                    A12, B12 = D2**2 * A1, D2**3 * B1
                    assert A12 == (D1 * D2) ** 2 * A
                    assert B12 == (D1 * D2) ** 3 * B
                    comp_checks += 1

    # 3. Rational 2-torsion persistence: y^2 = (x - r)(x^2 + r x + c) => E_D has (D*r, 0) for ALL D!
    for r in (-3, -1, 0, 1, 2, 4):
        for s in (-2, 1, 3):
            # Expand (x - r)(x - s)(x + r + s) = x^3 + A x + B
            A = -(r * r + r * s + s * s)
            B = r * s * (r + s)
            if disc(A, B) == 0:
                continue
            for root in (r, s, -(r + s)):
                assert root**3 + A * root + B == 0
                for D in (-7, -2, -1, 2, 3, 11):
                    xr = D * root
                    assert xr**3 + (D**2 * A) * xr + (D**3 * B) == 0
                    torsion_checks += 1

    # 4. Exact square-twist integral-point isomorphism (x, y) -> (k^2 x, k^3 y) on E_{k^2}
    #    Curve y^2 = x^3 - 4 x + 4 has integral points (0, 2), (1, 1), (2, 2), (-2, 2), (6, 14)
    pts = [(0, 2), (1, 1), (2, 2), (-2, 2), (6, 14)]
    A0, B0 = -4, 4
    for x, y in pts:
        assert y * y == x**3 + A0 * x + B0
        for k in (-4, -3, -2, -1, 1, 2, 3, 4, 5):
            D = k * k
            xk, yk = k * k * x, k * k * k * y
            assert yk * yk == xk**3 + (D**2 * A0) * xk + (D**3 * B0)
            iso_checks += 1

    payload = f"twist={twist_checks}|comp={comp_checks}|tors={torsion_checks}|iso={iso_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"ELLIPTIC_TWIST_AUDIT: {twist_checks} Delta/j-invariance, {comp_checks} composition, {torsion_checks} 2-torsion persistence & {iso_checks} square-twist iso checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
