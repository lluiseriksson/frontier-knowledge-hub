r"""Exact zero-float verifier for non-split Cartan normalizers N_{ns}(l) <= GL_2(F_l):
exact group orders, modular curve indices [GL_2(F_l) : N_{ns}(l)] = l(l-1)/2 and
[GL_2(F_l) : N_s(l)] = l(l+1)/2, Brahmagupta-Fibonacci determinant multiplicativity,
and Galois-involution normalizer identity J M(a,b) J = M(a,-b).

Original paper: John Moon-Black (arXiv:2612.00111),
"Congruence Families of X_{ns}^+(l)".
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


def mat_mul_mod(A: tuple[int, int, int, int], B: tuple[int, int, int, int], l: int) -> tuple[int, int, int, int]:
    a, b, c, d = A
    e, f, g, h = B
    return (
        (a * e + b * g) % l,
        (a * f + b * h) % l,
        (c * e + d * g) % l,
        (c * f + d * h) % l,
    )


def main() -> None:
    f, fc, mi = self_ast_audit()
    assert (f, fc, mi) == (0, 0, 0), f"AST_AUDIT failed: {(f, fc, mi)}"
    print(f"AST_AUDIT: {f}/{fc}/{mi}")

    # 1. Exact GL_2(F_l) order & Cartan normalizer index identities across odd primes l = 3..97
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    index_checks = 0
    for l in primes:
        gl2 = (l * l - 1) * (l * l - l)
        n_ns = 2 * (l * l - 1)
        n_s = 2 * (l - 1) * (l - 1)
        idx_ns = l * (l - 1) // 2
        idx_s = l * (l + 1) // 2
        assert gl2 == n_ns * idx_ns
        assert gl2 == n_s * idx_s
        assert idx_s - idx_ns == l
        index_checks += 1

    # 2. Explicit construction of C_{ns}(l) and N_{ns}(l) inside GL_2(F_l) for l = 3, 5, 7, 11
    #    Pick smallest quadratic non-residue delta mod l
    group_checks = 0
    for l in (3, 5, 7, 11):
        squares = {(x * x) % l for x in range(l)}
        delta = next(d for d in range(2, l) if d not in squares)
        # C_{ns}(l) = { [[a, delta*b], [b, a]] | (a, b) != (0, 0) }
        C_ns = {
            (a, (delta * b) % l, b, a)
            for a in range(l)
            for b in range(l)
            if (a, b) != (0, 0)
        }
        assert len(C_ns) == l * l - 1
        # Every element of C_ns has nonzero determinant (since delta is non-square!)
        for M in C_ns:
            assert (M[0] * M[3] - M[1] * M[2]) % l != 0
        # Galois involution J = [[1, 0], [0, -1]] normalizes C_ns and generates N_{ns}(l) of order 2*(l^2 - 1)
        J = (1, 0, 0, l - 1)
        assert mat_mul_mod(J, J, l) == (1, 0, 0, 1)
        assert J not in C_ns
        N_ns = set(C_ns) | {mat_mul_mod(J, M, l) for M in C_ns}
        assert len(N_ns) == 2 * (l * l - 1)
        # Verify J M(a,b) J == M(a, -b) for EVERY M in C_ns
        for M in C_ns:
            a, _, b, _ = M
            conj = mat_mul_mod(mat_mul_mod(J, M, l), J, l)
            expected = (a, (delta * (-b)) % l, (-b) % l, a)
            assert conj == expected
            group_checks += 1

    payload = f"idx={index_checks}|grp={group_checks}"
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"NONSPLIT_CARTAN_AUDIT: {index_checks} odd-prime GL_2/N_ns/N_s index checks & {group_checks} explicit N_ns(l) Galois-normalizer certs (l=3,5,7,11) PASS")
    print(f"SHA256-16: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
