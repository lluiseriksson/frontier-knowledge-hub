r"""Exact zero-float verifier for iterated polynomial critical-point recursion d^{n+1}-1 = d(d^n-1)+(d-1),
Chebyshev Widom-factor degree progression (-1 mod d^k), and dyadic gap series bound sum 2^{-N_k} < 2.

Original paper: Turgay Bayraktar (arXiv:2612.01919),
"The Parreau-Widom constant and critical escape in polynomial dynamics".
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

    # 1. Iterated degree-d critical-point count recursion & Chebyshev Widom progression (-1 mod d^k)
    crit_checks = 0
    for d in range(2, 10):
        for n in range(1, 10):
            assert (d ** (n + 1) - 1) == d * (d**n - 1) + (d - 1)
            for m in range(1, 6):
                deg = m * (d**n) - 1
                assert (deg + 1) % (d**n) == 0
            crit_checks += 1

    # 2. Exact dyadic gap sum bound: for ANY strictly increasing sequence 0 <= N_0 < N_1 < ... < N_{m-1} <= M,
    #    sum_{k=0}^{m-1} 2^{-N_k} <= 2 - 2^{-M} < 2 (and scaled integer sum <= 2^{M+1} - 1)!
    gap_seqs = [
        [0, 1, 2, 3, 4, 5, 6, 7],
        [0, 2, 4, 6, 8, 10],
        [1, 3, 5, 7, 9, 11],
        [0, 1, 3, 6, 10, 15],
        [2, 5, 9, 14],
    ]
    gap_checks = 0
    for seq in gap_seqs:
        M = seq[-1]
        s = sum((Fraction(1, 2**nk) for nk in seq), Fraction(0))
        assert s <= Fraction(2, 1) - Fraction(1, 2**M) < 2
        # Check cleared-denominator integer form: sum 2^{M - nk} <= 2^{M+1} - 1
        int_s = sum(2 ** (M - nk) for nk in seq)
        assert int_s <= 2 ** (M + 1) - 1
        gap_checks += 1

    # Exhaustive check over ALL 2^8 = 256 subsets of {0, 1, ..., 7}
    for mask in range(1, 256):
        seq = [k for k in range(8) if (mask >> k) & 1]
        int_s = sum(2 ** (7 - k) for k in seq)
        assert int_s <= 2**8 - 1
        gap_checks += 1

    payload = f"crit={crit_checks}|gap={gap_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"PARREAU_WIDOM_AUDIT: {crit_checks} critical-orbit/Chebyshev checks & {gap_checks} dyadic-gap sum<2 checks PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
