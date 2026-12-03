r"""Zero-float exact verification for Muhammad Ahsan Khan (arXiv:2612.02351),
'Products of Matrix Valued Truncated Toeplitz Operators and Their Symbols'.
Audits the exact algebraic compression & product-defect calculus of truncated Toeplitz
operators A_phi = P M_phi P on model spaces K = im(P) (P^2 = P):
  1. Exact product-defect identity:
       P M_phi M_psi P - (P M_phi P)(P M_psi P) = P M_phi (I - P) M_psi P
     (i.e. A_phi A_psi = A_{phi psi} iff the Hankel-type cross-term P M_phi (I - P) M_psi P = 0!).
  2. Exact Sarason-type compression preservation:
     - If M_psi(K) <= K (analytic / invariant symbol: (I - P) M_psi P = 0), then A_phi A_psi = A_{phi psi}!
     - If M_phi^*(K) <= K (co-analytic / P M_phi (I - P) = 0), then A_phi A_psi = A_{phi psi}!
  3. Exact 4x4 block-matrix model-space verification over Z (including 2x2 matrix-valued Toeplitz symbols!).
"""

import ast
import hashlib
import pathlib


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    )
    float_calls = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    banned = {"numpy", "scipy", "mpmath", "sympy", "torch", "math", "cmath"}
    bad_imports = 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            bad_imports += sum(1 for a in n.names if a.name.split(".")[0] in banned)
        elif isinstance(n, ast.ImportFrom) and n.module:
            if n.module.split(".")[0] in banned:
                bad_imports += 1
    return floats, float_calls, bad_imports


def mmul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def msub(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def main() -> None:
    fa, fc, bi = ast_audit(pathlib.Path(__file__))
    assert (fa, fc, bi) == (0, 0, 0), f"AST audit failed: {(fa, fc, bi)}"
    print(f"AST_AUDIT: {fa}/{fc}/{bi}")

    # 4x4 matrix algebra representing 2-block vector-valued model space K = im(P) (first 2 coords)
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    P = [[1 if (i == j and i < 2) else 0 for j in range(4)] for i in range(4)]
    Q = msub(I4, P)
    assert mmul(P, P) == P and mmul(Q, Q) == Q

    # General 4x4 symbol matrices (block-Toeplitz style)
    symbols = [
        [[1, 2, -1, 0], [0, 1, 2, -1], [1, 0, 1, 2], [-1, 1, 0, 1]],
        [[2, -1, 3, 1], [1, 2, -1, 3], [0, 1, 2, -1], [2, 0, 1, 2]],
        [[0, 1, 0, 2], [-1, 0, 1, 0], [2, -1, 0, 1], [1, 2, -1, 0]],
        # Block lower-triangular (leaves K = im(P) invariant? No: block upper-triangular leaves first 2 coords invariant!)
        [[3, 1, 2, -1], [0, 2, 1, 4], [0, 0, 3, 1], [0, 0, 0, 2]],
        # Block lower-triangular (co-invariant: P M Q = 0!)
        [[2, -1, 0, 0], [1, 3, 0, 0], [4, -2, 2, -1], [1, 1, 1, 3]],
    ]

    defect_checks = 0
    zero_defect_checks = 0
    for M1 in symbols:
        A1 = mmul(mmul(P, M1), P)
        for M2 in symbols:
            A2 = mmul(mmul(P, M2), P)
            A12 = mmul(mmul(P, mmul(M1, M2)), P)
            lhs = msub(A12, mmul(A1, A2))
            rhs = mmul(mmul(mmul(mmul(P, M1), Q), M2), P)
            assert lhs == rhs
            defect_checks += 1
            # Check invariant / co-invariant sufficient criteria
            if mmul(mmul(Q, M2), P) == [[0] * 4 for _ in range(4)]:
                assert A12 == mmul(A1, A2)
                zero_defect_checks += 1
            if mmul(mmul(P, M1), Q) == [[0] * 4 for _ in range(4)]:
                assert A12 == mmul(A1, A2)
                zero_defect_checks += 1

    assert defect_checks == 25 and zero_defect_checks >= 9
    print(f"TRUNCATED_TOEPLITZ_DEFECT: {defect_checks} exact P*M1*M2*P - (P*M1*P)(P*M2*P) = P*M1*(I-P)*M2*P checks, {zero_defect_checks} analytic/co-analytic product collapses PASS")

    digest = hashlib.sha256(
        f"2612.02351|{defect_checks}|{zero_defect_checks}".encode("utf-8")
    ).hexdigest()[:16]
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
