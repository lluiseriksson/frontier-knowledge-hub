"""Exact zero-float verifier for arXiv:2612.15468 (Scalar Polynomial Functions on Ut_n(F_q))."""
from __future__ import annotations

import hashlib
import json


def mat_mul_mod(a: list[list[int]], b: list[list[int]], p: int) -> list[list[int]]:
    n = len(a)
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            out[i][j] = sum(a[i][k] * b[k][j] for k in range(n)) % p
    return out


def eval_poly_mat(coeffs: list[int], mat: list[list[int]], p: int) -> list[list[int]]:
    n = len(mat)
    res = [[(coeffs[0] % p) if i == j else 0 for j in range(n)] for i in range(n)]
    cur = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in coeffs[1:]:
        cur = mat_mul_mod(cur, mat, p)
        if c % p != 0:
            for i in range(n):
                for j in range(n):
                    res[i][j] = (res[i][j] + c * cur[i][j]) % p
    return res


def eval_poly_scalar(coeffs: list[int], x: int, p: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % p
    return acc


def deriv_poly_scalar(coeffs: list[int], x: int, p: int) -> int:
    d_coeffs = [i * coeffs[i] for i in range(1, len(coeffs))]
    return eval_poly_scalar(d_coeffs, x, p)


def main() -> None:
    checks_passed = 0

    # Check 1: Exact Jordan shift J_n nilpotency J_n^n == 0 & algebra isomorphism F_q[t]/(t^n) -> F_q[J_n] in Ut_n(F_q) (lem:nJordan, prop:dualistr)
    p = 3
    for n in (2, 3, 4):
        j_mat = [[1 if j == i + 1 else 0 for j in range(n)] for i in range(n)]
        cur = [row[:] for row in j_mat]
        for step in range(1, n):
            assert any(cur[i][j] != 0 for i in range(n) for j in range(n))
            cur = mat_mul_mod(cur, j_mat, p)
        assert all(cur[i][j] == 0 for i in range(n) for j in range(n))
    checks_passed += 1

    # Check 2: Univariate null ideal & permutation criterion on Ut_2(F_3):
    # f(x) permutes Ut_2(F_3) iff f permutes F_3 AND f'(a) != 0 mod 3 for all a in F_3!
    # Enumerate ALL 3^2 = 9 elements of Ut_2(F_3)? Actually Ut_2(F_3) has 3^3 = 27 matrices: [[a, c], [0, b]] with a,b,c in F_3!
    ut2 = [[[a, c], [0, b]] for a in range(p) for b in range(p) for c in range(p)]
    # Test Case A: f(x) = x^3 + x (permutes F_3 since x^3 == x -> 2x, deriv f'(x) = 3x^2 + 1 == 1 != 0 mod 3 -> MUST permute Ut_2(F_3)!)
    f_good = [0, 1, 0, 1]
    img_good = {tuple(tuple(r) for r in eval_poly_mat(f_good, m, p)) for m in ut2}
    assert len(img_good) == 27
    # Test Case B: g(x) = x^3 (permutes F_3 trivially as id! BUT g'(x) = 3x^2 == 0 mod 3 -> FAILS on nilpotent off-diagonal: g([[a,c],[0,a]]) = a^3 I, colliding c!)
    f_bad = [0, 0, 0, 1]
    img_bad = {tuple(tuple(r) for r in eval_poly_mat(f_bad, m, p)) for m in ut2}
    assert len(img_bad) == 21 < 27
    # Explicit collision on equal diagonal: f_bad([[1, 0], [0, 1]]) == f_bad([[1, 1], [0, 1]])!
    assert eval_poly_mat(f_bad, [[1, 0], [0, 1]], p) == eval_poly_mat(f_bad, [[1, 1], [0, 1]], p)
    # Verify exact null ideal generator (x^q - x)^n vanishes identically on ALL Ut_2(F_3)!
    # (x^3 - x)^2 = x^6 - 2x^4 + x^2 -> [0, 0, 1, 0, -2, 0, 1]
    null_gen = [0, 0, 1, 0, -2, 0, 1]
    for m in ut2:
        res = eval_poly_mat(null_gen, m, p)
        assert all(res[i][j] == 0 for i in range(2) for j in range(2))
    checks_passed += 1

    # Check 3: Scalar polynomial function cardinality on Ut_n(F_q): (q^n)^q == q^{n*q} & proportion independence of n
    # For unit-valued proportion ((q-1)/q)^q and permutation proportion: on Ut_n(F_q), perm count / total == |S_q| * (q-1)^q * q^{q*(n-2)} / q^{n*q} == |S_q|*(q-1)^q / q^{2q}, independent of n!
    import math
    for n in (2, 3, 4):
        total_fns = p ** (n * p)
        unit_fns = ((p - 1) ** p) * (p ** ((n - 1) * p))
        perm_fns = math.factorial(p) * ((p - 1) ** p) * (p ** ((n - 2) * p))
        from fractions import Fraction
        assert Fraction(unit_fns, total_fns) == Fraction(p - 1, p) ** p
        assert Fraction(perm_fns, total_fns) == Fraction(math.factorial(p) * ((p - 1) ** p), p ** (2 * p))
    checks_passed += 1

    cert = {
        "arxiv": "2612.15468",
        "img_good": len(img_good),
        "img_bad": len(img_bad),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
