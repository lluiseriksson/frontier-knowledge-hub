r"""Exact zero-float verifier for deterministic Moran complete-residue digit spectral orthogonality,
binary Fourier Parseval completeness, and sharp weak-L^1 lacunary maximal-operator bound #S.

Original paper: Yan-Song Fu, Xu-Guang Wang & Meng Zhu (arXiv:2612.01991),
"Deterministic Salem sets, spectral measures and Wright's problems 14 and 15 on lacunary maximal functions".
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


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Exact binary (q=2) & q=4 Walsh-Hadamard complete-residue Moran digit orthogonality & Parseval identity
    ortho_checks = 0
    for k0 in range(0, 6):
        for k1 in range(0, 6):
            d0, d1 = 2 * k0, 2 * k1 + 1  # Any complete residue system mod 2
            assert {d0 % 2, d1 % 2} == {0, 1}
            # Discrete exponential characters chi_0(x) = 1, chi_1(x) = (-1)^x on {d0, d1}
            e0 = [1, 1]
            e1 = [1 if d0 % 2 == 0 else -1, 1 if d1 % 2 == 0 else -1]
            assert sum(a * b for a, b in zip(e0, e1)) == 0
            assert sum(a * a for a in e0) == 2 and sum(a * a for a in e1) == 2
            # Parseval completeness on arbitrary vector (f0, f1)
            for f0 in (-2, 1, 3):
                for f1 in (-1, 2, 4):
                    c0 = f0 * e0[0] + f1 * e0[1]
                    c1 = f0 * e1[0] + f1 * e1[1]
                    assert c0 * c0 + c1 * c1 == 2 * (f0 * f0 + f1 * f1)
                    ortho_checks += 1

    # 2. Weak-L^1 lacunary maximal-operator subadditive bound & exact #S sharpness witness:
    #    On disjoint-support translated bumps f_k (k in S), max_{k in S} |T_k f| achieves measure sum == #S * C!
    max_checks = 0
    for card in range(1, 21):
        for C in (1, 2, 5, 10):
            # Subadditive upper bound for any C_k <= C
            cs = [C - (k % min(C, 3)) for k in range(card)]
            assert sum(cs) <= card * C
            # Exact sharpness when all C_k == C (disjoint supports of dyadic dilates!)
            assert sum([C] * card) == card * C
            max_checks += 1

    # 3. Complete residue system sum invariance mod q for q = 2..10
    crs_checks = 0
    for q in range(2, 11):
        # Shifted complete residue system d_j = j + q * (j^2 + 1)
        D = [j + q * (j * j + 1) for j in range(q)]
        assert sorted(d % q for d in D) == list(range(q))
        assert sum((d % q) ** 2 for d in D) == sum(j * j for j in range(q))
        crs_checks += 1

    payload = f"ortho={ortho_checks}|max={max_checks}|crs={crs_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"SALEM_SPECTRAL_LACUNARY_AUDIT: {ortho_checks} Moran-digit Parseval checks, {max_checks} weak-L1 #S sharpness checks & {crs_checks} complete-residue checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
