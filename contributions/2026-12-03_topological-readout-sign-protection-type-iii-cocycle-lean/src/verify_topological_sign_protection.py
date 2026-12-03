r"""Exact zero-float verifier for coherent-record topological sign protection:
nonnegative Gram-overlap sign preservation, Type-III Z_2^3 3-cocycle identity (all 4096 quadruples),
nontrivial slant-product Type-III invariant (-1), and quadratic ratio perturbation stability.

Original paper: Yi Liang (arXiv:2612.01317),
"Coherent records protect the sign of a topological readout".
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


def cocycle_type3(a: int, b: int, c: int) -> int:
    """Type-III Z_2^3 3-cocycle omega(a, b, c) = (-1)^(a_0 * b_1 * c_2) on 3-bit ints."""
    bit = ((a >> 0) & 1) & ((b >> 1) & 1) & ((c >> 2) & 1)
    return -1 if bit else 1


def slant_product(g: int, a: int, b: int) -> int:
    """Slant product (i_g omega)(a, b) = omega(g, a, b) * omega(a, b, g) / omega(a, g, b) for Z_2^3."""
    return cocycle_type3(g, a, b) * cocycle_type3(a, b, g) * cocycle_type3(a, g, b)


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Exhaustive 3-cocycle condition over ALL 8^4 = 4096 quadruples (a, b, c, d) in (Z_2^3)^4:
    #    delta omega(a,b,c,d) = omega(b,c,d) * omega(a^b,c,d) * omega(a,b^c,d) * omega(a,b,c^d) * omega(a,b,c) = 1
    cocycle_checks = 0
    for a in range(8):
        for b in range(8):
            for c in range(8):
                for d in range(8):
                    prod = (
                        cocycle_type3(b, c, d)
                        * cocycle_type3(a ^ b, c, d)
                        * cocycle_type3(a, b ^ c, d)
                        * cocycle_type3(a, b, c ^ d)
                        * cocycle_type3(a, b, c)
                    )
                    assert prod == 1
                    cocycle_checks += 1

    # 2. Exact Type-III topological invariant: slant-product commutator
    #    chi_g(a, b) = (i_g omega)(a, b) / (i_g omega)(b, a) = -1 for g=1 (001), a=2 (010), b=4 (100)!
    g, a, b = 1, 2, 4
    inv_type3 = slant_product(g, a, b) * slant_product(g, b, a)
    assert inv_type3 == -1

    # 3. Positive Gram-overlap sign protection & quadratic ratio stability
    sign_checks = 0
    for s in (-1, 1):
        for num in range(1, 11):
            for den in range(1, 6):
                gram = Fraction(num, den)
                val = gram * s
                assert (val > 0) == (s == 1)
                assert (val < 0) == (s == -1)
                sign_checks += 1

    # Quadratic ratio stability: T = s*(1 - e^2*u), C = 1 - e^2*v => |T/C - s| <= 2*|u-v|*e^2 when e^2*v <= 1/2
    stab_checks = 0
    for s in (-1, 1):
        for u in (-3, -1, 0, 2, 4):
            for v in (0, 1, 2, 3):
                for e_den in (4, 8, 16):
                    e = Fraction(1, e_den)
                    T = s * (1 - e * e * u)
                    C = 1 - e * e * v
                    assert C >= Fraction(1, 2)
                    assert abs(T / C - s) <= 2 * abs(u - v) * e * e
                    stab_checks += 1

    payload = f"cocycle={cocycle_checks}|inv={inv_type3}|sign={sign_checks}|stab={stab_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"TOPOLOGICAL_SIGN_PROTECTION_AUDIT: {cocycle_checks} Z_2^3 Type-III 3-cocycle checks, invariant={inv_type3}, {sign_checks} Gram sign-protection & {stab_checks} quadratic-ratio checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
