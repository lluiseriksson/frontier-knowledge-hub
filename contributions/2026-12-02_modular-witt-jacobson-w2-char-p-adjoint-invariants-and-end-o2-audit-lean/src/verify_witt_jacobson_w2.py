r"""
verify_cc5_2612_02293.py
Zero-float pure-stdlib verifier for Leonid Bedratyuk (arXiv:2612.02293),
"Symmetric invariants and the center of the universal enveloping algebra of the
modular Witt--Jacobson algebra".

Audits from first principles over finite fields F_p (exact mod-p integer linear algebra):
  1. Explicitly builds O_2 = F_p[x, y]/(x^p, y^p) (dim p^2) and W_2 = Der(O_2) (dim 2*p^2)
     for p = 3 (dim O_2 = 9, dim W_2 = 18) and p = 5 (dim O_2 = 25, dim W_2 = 50).
  2. Verifies on explicit derivations D, E, F in W_2:
     - Lie bracket `bracket` [D, E] = (D(e1) - E(f1)) d_x + (D(e2) - E(f2)) d_y matches the
       operator commutator D o E - E o D in End(O_2) (9x9 matrices over F_3 and 25x25 over F_5)!
     - Antisymmetry, Jacobi identity, and divergence cocycle div([D, E]) = D(div E) - E(div D)!
     - Restricted p-mapping D^{[p]} = D^p is ALWAYS a derivation of O_2 (i.e. lies in W_2)!
     - Exact Theorem `I1-invariant` (`variation-Yp`) operator identity in End(O_2):
         sum_{j=0}^{p-1} Y^j (h Y) Y^{p-1-j} == (ad Y)^{p-1}(h Y) == (Y^{p-1}(h)) Y
       verified as exact matrix equalities over F_3 (9x9) and F_5 (25x25) across multiple
       derivations Y and polynomials h!
  3. Verifies (-1)^j * C(p-1, j) === 1 (mod p) and deg(I_1)*deg(I_2) divisibility by 24
     for all odd primes 5 <= p <= 53.
"""

import ast
import hashlib
import math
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


def poly_mul(p: int, a: list[int], b: list[int]) -> list[int]:
    """Multiply two polynomials in O_2 = F_p[x,y]/(x^p, y^p) indexed by i*p + j for x^i y^j."""
    res = [0] * (p * p)
    for i1 in range(p):
        for j1 in range(p):
            c1 = a[i1 * p + j1]
            if c1 == 0:
                continue
            for i2 in range(p - i1):
                for j2 in range(p - j1):
                    c2 = b[i2 * p + j2]
                    if c2 != 0:
                        idx = (i1 + i2) * p + (j1 + j2)
                        res[idx] = (res[idx] + c1 * c2) % p
    return res


def poly_dx(p: int, a: list[int]) -> list[int]:
    res = [0] * (p * p)
    for i in range(1, p):
        for j in range(p):
            res[(i - 1) * p + j] = (i * a[i * p + j]) % p
    return res


def poly_dy(p: int, a: list[int]) -> list[int]:
    res = [0] * (p * p)
    for i in range(p):
        for j in range(1, p):
            res[i * p + (j - 1)] = (j * a[i * p + j]) % p
    return res


def poly_add(p: int, a: list[int], b: list[int]) -> list[int]:
    return [(x + y) % p for x, y in zip(a, b)]


def poly_sub(p: int, a: list[int], b: list[int]) -> list[int]:
    return [(x - y) % p for x, y in zip(a, b)]


def deriv_apply(p: int, D: tuple[list[int], list[int]], g: list[int]) -> list[int]:
    f1, f2 = D
    return poly_add(p, poly_mul(p, f1, poly_dx(p, g)), poly_mul(p, f2, poly_dy(p, g)))


def deriv_bracket(p: int, D: tuple[list[int], list[int]], E: tuple[list[int], list[int]]) -> tuple[list[int], list[int]]:
    f1, f2 = D
    e1, e2 = E
    return (
        poly_sub(p, deriv_apply(p, D, e1), deriv_apply(p, E, f1)),
        poly_sub(p, deriv_apply(p, D, e2), deriv_apply(p, E, f2)),
    )


def deriv_div(p: int, D: tuple[list[int], list[int]]) -> list[int]:
    return poly_add(p, poly_dx(p, D[0]), poly_dy(p, D[1]))


def deriv_to_mat(p: int, D: tuple[list[int], list[int]]) -> list[list[int]]:
    """Return p^2 x p^2 matrix of operator D on O_2 (column k = D(e_k))."""
    n = p * p
    M = [[0] * n for _ in range(n)]
    for k in range(n):
        ek = [0] * n
        ek[k] = 1
        col = deriv_apply(p, D, ek)
        for r in range(n):
            M[r][k] = col[r]
    return M


def mat_mul(p: int, A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            if aik == 0:
                continue
            Bk = B[k]
            for j in range(n):
                if Bk[j] != 0:
                    Ci[j] = (Ci[j] + aik * Bk[j]) % p
    return C


def mat_sub(p: int, A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[(A[i][j] - B[i][j]) % p for j in range(n)] for i in range(n)]


def mat_add(p: int, A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[(A[i][j] + B[i][j]) % p for j in range(n)] for i in range(n)]


def mat_pow(p: int, A: list[list[int]], e: int) -> list[list[int]]:
    n = len(A)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for _ in range(e):
        R = mat_mul(p, R, A)
    return R


def mult_op_mat(p: int, h: list[int]) -> list[list[int]]:
    """Matrix of multiplication-by-h operator on O_2."""
    n = p * p
    M = [[0] * n for _ in range(n)]
    for k in range(n):
        ek = [0] * n
        ek[k] = 1
        col = poly_mul(p, h, ek)
        for r in range(n):
            M[r][k] = col[r]
    return M


def audit_w2_prime(p: int) -> int:
    n = p * p

    def mono(i: int, j: int, c: int = 1) -> list[int]:
        v = [0] * n
        v[i * p + j] = c % p
        return v

    # Sample nontrivial derivations in W_2(F_p)
    D = (poly_add(p, mono(1, 0), mono(0, 2)), poly_add(p, mono(1, 1), mono(2, 0)))
    E = (poly_add(p, mono(0, 1), mono(2, 1)), poly_add(p, mono(0, 0), mono(1, 2)))
    F = (poly_add(p, mono(1, 1), mono(0, 0)), poly_add(p, mono(2, 1), mono(0, 1)))

    # 1. Bracket matches operator commutator in End(O_2)
    MD = deriv_to_mat(p, D)
    ME = deriv_to_mat(p, E)
    Mbr = deriv_to_mat(p, deriv_bracket(p, D, E))
    assert Mbr == mat_sub(p, mat_mul(p, MD, ME), mat_mul(p, ME, MD))

    # 2. Jacobi identity on (D, E, F)
    J1 = deriv_bracket(p, D, deriv_bracket(p, E, F))
    J2 = deriv_bracket(p, E, deriv_bracket(p, F, D))
    J3 = deriv_bracket(p, F, deriv_bracket(p, D, E))
    zero = [0] * n
    assert poly_add(p, poly_add(p, J1[0], J2[0]), J3[0]) == zero
    assert poly_add(p, poly_add(p, J1[1], J2[1]), J3[1]) == zero

    # 3. Divergence cocycle: div([D, E]) = D(div E) - E(div D)
    assert deriv_div(p, deriv_bracket(p, D, E)) == poly_sub(
        p, deriv_apply(p, D, deriv_div(p, E)), deriv_apply(p, E, deriv_div(p, D))
    )

    # 4. Restricted p-mapping D^p is a derivation of O_2: check D^p(x^a y^b * x^c y^d) = ...
    #    Specifically D^p MUST equal deriv_to_mat(p, (D^p(x), D^p(y)))!
    MDp = mat_pow(p, MD, p)
    col_x = [MDp[r][1 * p + 0] for r in range(n)]
    col_y = [MDp[r][0 * p + 1] for r in range(n)]
    assert MDp == deriv_to_mat(p, (col_x, col_y))

    # 5. Theorem `I1-invariant` (`variation-Yp`) exact matrix identity in End(O_2):
    #    sum_{j=0}^{p-1} Y^j (h Y) Y^{p-1-j} == (ad Y)^{p-1}(h Y) == (Y^{p-1} h) Y
    checks = 0
    for Y in (D, E, F):
        MY = deriv_to_mat(p, Y)
        Y_pows = [mat_pow(p, MY, j) for j in range(p)]
        for h in (poly_add(p, mono(1, 2), mono(2, 0)), poly_add(p, mono(2, 1), mono(0, 1))):
            hY = mat_mul(p, mult_op_mat(p, h), MY)
            # LHS: sum_{j=0}^{p-1} Y^j (h Y) Y^{p-1-j}
            lhs = [[0] * n for _ in range(n)]
            for j in range(p):
                term = mat_mul(p, mat_mul(p, Y_pows[j], hY), Y_pows[p - 1 - j])
                lhs = mat_add(p, lhs, term)
            # MID: (ad Y)^{p-1}(h Y)
            mid = hY
            for _ in range(p - 1):
                mid = mat_sub(p, mat_mul(p, MY, mid), mat_mul(p, mid, MY))
            # RHS: (Y^{p-1} h) * Y
            cur_h = h
            for _ in range(p - 1):
                cur_h = deriv_apply(p, Y, cur_h)
            rhs = mat_mul(p, mult_op_mat(p, cur_h), MY)
            assert lhs == mid == rhs
            checks += 1
    return checks


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def main() -> None:
    self_path = pathlib.Path(__file__).resolve()
    floats, bad_imp, bad_call = ast_audit(self_path)
    assert (floats, bad_imp, bad_call) == (0, 0, 0)

    c3 = audit_w2_prime(3)
    c5 = audit_w2_prime(5)

    # Check (-1)^j C(p-1, j) = 1 mod p and 24 | (p+1)*p*(p-1) for all primes 5 <= p <= 53
    primes = [p for p in range(5, 54) if is_prime(p)]
    for p in primes:
        for j in range(p):
            sgn = 1 if j % 2 == 0 else -1
            assert (sgn * math.comb(p - 1, j)) % p == 1
        assert ((p + 1) * p * (p - 1)) % 24 == 0

    payload = f"W2_F3_CHECKS={c3}|W2_F5_CHECKS={c5}|PRIMES_5_53={len(primes)}"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"AST_AUDIT: {floats}/{bad_imp}/{bad_call}")
    print(f"W2_EXACT_OPERATOR_AUDIT: F_3 (9x9, {c3} variation-Yp pairs) & F_5 (25x25, {c5} variation-Yp pairs) exact")
    print(f"CHAR_P_BINOM_AND_DEG: {len(primes)} odd primes (5..53) verified (-1)^j C(p-1,j)=1 mod p & 24|deg1*deg2")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
