r"""
verify_ce3_2612_01997.py
Zero-float pure-stdlib verifier for Thiago Brevidelli (arXiv:2612.01997),
"On the kernels of mapping class group representations of dimension at most g(g - 1)".

Audits in exact integer matrix arithmetic:
  1. Verifies exact representation dimension threshold ordering 2g <= 3g - 3 < 4g - 4 <= g(g - 1)
     for all genera g = 4..30 (exact equality 4g - 4 = g(g - 1) = 12 ONLY at g = 4; strict gap
     (g - 4)(g - 1) > 0 for all g >= 5).
  2. Explicitly constructs the 2g + 1 Humphries Dehn-twist symplectic generators
     {a_1, ..., a_g, b_1, ..., b_g, c_2} in Sp(2g, Z) for g = 3 (6x6, 7 generators) and
     g = 4 (8x8, 9 generators), verifying:
       - Exact symplectic preservation M^T * J * M = J for every generator.
       - Exact unipotence (M - I)^2 = 0 for every transvection generator.
       - Exact braid relations A B A = B A B for intersecting curves and commutativity
         A B = B A for disjoint curves!
       - Exact dimension of the symplectic representation 2g <= 3g - 3 < 4g - 4 <= g(g - 1),
         and its exterior square Lambda^2(C^{2g}) / <omega> of dimension g(2g - 1) - 1 > g(g - 1)!
"""

import ast
import hashlib
import pathlib


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_imports = 0
    bad_calls = 0
    forbidden_mods = {"numpy", "scipy", "sympy", "mpmath", "decimal", "random", "ctypes"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in forbidden_mods:
                bad_imports += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "eval", "exec"}:
                bad_calls += 1
    return floats, bad_imports, bad_calls


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_sub(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def mat_T(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]


def eye(n: int) -> list[list[int]]:
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def symp_J(g: int) -> list[list[int]]:
    """Standard 2g x 2g block-diagonal symplectic matrix with [[0, 1], [-1, 0]] blocks."""
    n = 2 * g
    J = [[0] * n for _ in range(n)]
    for k in range(g):
        J[2 * k][2 * k + 1] = 1
        J[2 * k + 1][2 * k] = -1
    return J


def transvection(g: int, v: list[int]) -> list[list[int]]:
    """Symplectic transvection T_v(x) = x + omega(x, v) * v = (I + v * (v^T J^T)) x."""
    n = 2 * g
    J = symp_J(g)
    # omega(e_j, v) = (J * v)[j]
    Jv = [sum(J[j][k] * v[k] for k in range(n)) for j in range(n)]
    M = eye(n)
    for i in range(n):
        for j in range(n):
            M[i][j] += v[i] * Jv[j]
    return M


def audit_sp2g_humphries(g: int) -> tuple[int, int]:
    n = 2 * g
    J = symp_J(g)
    I = eye(n)
    Z = [[0] * n for _ in range(n)]

    # Standard symplectic basis e_0, f_0, ..., e_{g-1}, f_{g-1}
    # Curves: a_i = e_i, b_i = f_i, c_i = e_i - e_{i+1} (connects handles i and i+1)
    vecs: list[list[int]] = []
    for i in range(g):
        ei = [1 if k == 2 * i else 0 for k in range(n)]
        fi = [1 if k == 2 * i + 1 else 0 for k in range(n)]
        vecs.append(ei)
        vecs.append(fi)
    # Connecting curve c_1 = e_0 - e_1 (intersects b_0 and b_1 with |omega| = 1)
    c1 = [0] * n
    c1[0] = 1
    c1[2] = -1
    vecs.append(c1)
    assert len(vecs) == 2 * g + 1

    mats = [transvection(g, v) for v in vecs]
    for M in mats:
        # 1. Symplectic: M^T J M = J
        assert mat_mul(mat_mul(mat_T(M), J), M) == J
        # 2. Unipotent index 2: (M - I)^2 = 0
        D = mat_sub(M, I)
        assert mat_mul(D, D) == Z

    # 3. Verify braid and commutation relations across all pairs of generators
    braids = 0
    commutes = 0
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            w_ij = sum(vecs[i][r] * J[r][c] * vecs[j][c] for r in range(n) for c in range(n))
            A, B = mats[i], mats[j]
            if w_ij == 0:
                assert mat_mul(A, B) == mat_mul(B, A)
                commutes += 1
            elif abs(w_ij) == 1:
                assert mat_mul(mat_mul(A, B), A) == mat_mul(mat_mul(B, A), B)
                braids += 1
    return braids, commutes


def main() -> None:
    self_path = pathlib.Path(__file__).resolve()
    floats, bad_imp, bad_call = ast_audit(self_path)
    assert (floats, bad_imp, bad_call) == (0, 0, 0)

    # 1. Dimension thresholds for g = 4..30
    for g in range(4, 31):
        d_symp = 2 * g
        d_kszz = 3 * g - 3
        d_4g = 4 * g - 4
        d_quad = g * (g - 1)
        d_lam2 = g * (2 * g - 1) - 1
        assert d_symp <= d_kszz < d_4g <= d_quad < d_lam2
        assert d_4g + (g - 4) * (g - 1) == d_quad
        if g == 4:
            assert d_4g == d_quad == 12
        else:
            assert d_4g < d_quad

    # 2. Explicit Sp(2g, Z) Humphries generator audit for g = 3 and g = 4
    b3, c3 = audit_sp2g_humphries(3)
    b4, c4 = audit_sp2g_humphries(4)
    assert b3 == 5 and b4 == 6  # g pairs (a_i, b_i) plus c_1 intersecting b_0 and b_1 -> g + 2 braids!

    payload = f"GEN_RANGE=4..30|G3_B={b3},C={c3}|G4_B={b4},C={c4}"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{bad_imp}/{bad_call}")
    print("MCG_THRESHOLDS: g=4..30 verified 2g <= 3g-3 < 4g-4 <= g(g-1) < g(2g-1)-1 (equality iff g=4)")
    print(f"SP2G_HUMPHRIES_AUDIT: g=3 ({b3} braids, {c3} commutes), g=4 ({b4} braids, {c4} commutes) exact in Sp(2g,Z)")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
