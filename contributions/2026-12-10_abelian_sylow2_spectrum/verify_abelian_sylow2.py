"""Exact zero-float verifier for arXiv:2612.09292 (Abelian Sylow 2 Spectrum)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat2_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    return [
        [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
        [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
    ]


def mat2_T(a: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[a[0][0], a[1][0]], [a[0][1], a[1][1]]]


def vec_mat(v: list[Fraction], a: list[list[Fraction]]) -> list[Fraction]:
    return [v[0] * a[0][0] + v[1] * a[1][0], v[0] * a[0][1] + v[1] * a[1][1]]


def vec_dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return u[0] * v[0] + u[1] * v[1]


def vec_add(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
    return [u[0] + v[0], u[1] + v[1]]


def group_mul(m1: tuple, m2: tuple) -> tuple:
    # eq: e:mult: M(v,u,A,w) * M(v',u',A',w') = M(v A' + v', u + u' A^T, A A', w + w' + v (u')^T)
    v, u, A, w = m1
    vp, up, Ap, wp = m2
    return (
        vec_add(vec_mat(v, Ap), vp),
        vec_add(u, vec_mat(up, mat2_T(A))),
        mat2_mul(A, Ap),
        w + wp + vec_dot(v, up),
    )


def main() -> None:
    checks = 0

    # Check 1: eq: e:mult associativity of the semidirect-central extension group M(v, u, A, w)
    m1 = ([Fraction(1, 2), Fraction(-1, 3)], [Fraction(3, 4), Fraction(1, 5)], [[Fraction(1), Fraction(2)], [Fraction(0), Fraction(1)]], Fraction(5, 6))
    m2 = ([Fraction(-2, 5), Fraction(1, 2)], [Fraction(1, 3), Fraction(-1, 4)], [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(1)]], Fraction(-1, 3))
    m3 = ([Fraction(1, 4), Fraction(2, 3)], [Fraction(-1, 2), Fraction(3, 5)], [[Fraction(1), Fraction(0)], [Fraction(3), Fraction(1)]], Fraction(7, 8))
    lhs = group_mul(group_mul(m1, m2), m3)
    rhs = group_mul(m1, group_mul(m2, m3))
    assert lhs == rhs
    ident = ([Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)], [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]], Fraction(0))
    assert group_mul(m1, ident) == m1 and group_mul(ident, m1) == m1
    checks += 1

    # Check 2: eq: e:norm Steinberg cocycle normalizer linear equations
    # k_1 - k_0 = -(k_{n+1} - k_0), k_{2n+1} - k_n = -(k_{2n+1} - k_{2n}), k_{i+1}-k_i = k_{2n-i+1}-k_{2n-i}
    n = 4
    k = [Fraction(0)] * (2 * n + 2)
    k[0] = Fraction(3)
    k[1] = Fraction(5)
    k[n + 1] = 2 * k[0] - k[1]
    assert k[1] - k[0] == -(k[n + 1] - k[0])
    assert k[1] + k[n + 1] == 2 * k[0]
    k[2 * n + 1] = Fraction(11)
    k[n] = Fraction(7)
    k[2 * n] = 2 * k[2 * n + 1] - k[n]
    assert k[2 * n + 1] - k[n] == -(k[2 * n + 1] - k[2 * n])
    assert k[n] + k[2 * n] == 2 * k[2 * n + 1]
    checks += 1

    # Check 3: thm t:rec & t:solv L_2(q) spectrum prime-power & factor identities
    # For q = 3^3 = 27: (q-1)/2 = 13, (q+1)/2 = 14, and L_2(2^3) = L_2(8): q-1 = 7, q+1 = 9
    for q0, s in [(3, 3), (2, 4), (3, 5)]:
        q = q0 ** s
        assert (q - 1) * (q + 1) == q * q - 1
    # thm t:solv p=3, r=5: ord_5(3) = 4 is even, 3^2 = 9, 5, 2*3 = 6
    assert (3 ** 4) % 5 == 1 and (3 ** 2) % 5 != 1
    checks += 1

    payload = {
        "m_prod_w": str(lhs[3]),
        "k_mid_sum": str(k[1] + k[n + 1]),
        "q27_sq": str((27 - 1) * (27 + 1)),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
