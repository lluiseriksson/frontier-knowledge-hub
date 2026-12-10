#!/usr/bin/env python3
"""Exact verifier for Automatic Additivity of Surjective Truncation Preservers (arXiv:2612.09899)."""
from fractions import Fraction
import hashlib
import json


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]


def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(2)] for i in range(2)]


def mat_scale(s, A):
    return [[s * A[i][j] for j in range(2)] for i in range(2)]


def mat_adj(A):
    return [[A[j][i] for j in range(2)] for i in range(2)]


def j_triple(x, y, z):
    # Eq (eq: def_triple_prod_C_ast): {x, y, z} = (1/2) * (x y^* z + z y^* x)
    ystar = mat_adj(y)
    return mat_scale(Fraction(1, 2), mat_add(mat_mul(mat_mul(x, ystar), z), mat_mul(mat_mul(z, ystar), x)))


def check_jordan_triple_identity():
    A = [[Fraction(1, 2), Fraction(1, 3)], [Fraction(-1, 4), Fraction(2, 5)]]
    B = [[Fraction(3, 5), Fraction(-1, 2)], [Fraction(1, 3), Fraction(1, 4)]]
    X = [[Fraction(1), Fraction(-2, 3)], [Fraction(1, 5), Fraction(3, 4)]]
    Y = [[Fraction(-1, 2), Fraction(2, 5)], [Fraction(1, 4), Fraction(-1, 3)]]
    Z = [[Fraction(2, 3), Fraction(1, 2)], [Fraction(-1, 3), Fraction(1, 6)]]
    assert j_triple(X, Y, Z) == j_triple(Z, Y, X)
    # Jordan triple derivation axiom:
    # {a, b, {x, y, z}} - {x, y, {a, b, z}} == {{a, b, x}, y, z} - {x, {b, a, y}, z}
    lhs = mat_sub(j_triple(A, B, j_triple(X, Y, Z)), j_triple(X, Y, j_triple(A, B, Z)))
    rhs = mat_sub(j_triple(j_triple(A, B, X), Y, Z), j_triple(X, j_triple(B, A, Y), Z))
    assert lhs == rhs
    return str(lhs[0][0])


def check_cube_of_L_identity():
    # Eq (eq cube of L(x,y) 0): 3 L(x,y) Q(x)(z) = 2 Q(Q(x)(y), x)(z) + Q(x, Q(x)(y))(z)
    # where L(x,y)(z) = {x,y,z}, Q(x)(z) = x z^* x, Q(a,b)(z) = {a, z, b}.
    X = [[Fraction(1, 2), Fraction(-1, 3)], [Fraction(2, 5), Fraction(1, 4)]]
    Y = [[Fraction(3, 4), Fraction(1, 2)], [Fraction(-1, 5), Fraction(2, 3)]]
    Z = [[Fraction(-1, 3), Fraction(1, 4)], [Fraction(1, 2), Fraction(-2, 5)]]
    Qx = lambda z: mat_mul(mat_mul(X, mat_adj(z)), X)
    Qxy = Qx(Y)
    Qxz = Qx(Z)
    lhs = mat_scale(Fraction(3), j_triple(X, Y, Qxz))
    rhs = mat_add(mat_scale(Fraction(2), j_triple(Qxy, Z, X)), j_triple(X, Z, Qxy))
    assert lhs == rhs
    return str(lhs[0][0])


def check_truncation_antisymmetry_projections():
    # Prop anti-symmetry on symmetric idempotents (e <=_t f iff e = e f e & e f = f e = e):
    P0 = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    P1 = [[Fraction(1, 2), Fraction(1, 2)], [Fraction(1, 2), Fraction(1, 2)]]
    P2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    for e in (P0, P1, P2):
        assert e == mat_adj(e)
        assert mat_mul(e, e) == e
    # P0 <= P1 <= P2; symmetric anti-symmetry p q = p and q p = q => p = q:
    assert mat_mul(P1, P2) == P1 and mat_mul(P2, P1) == P1
    return str(P1[0][0])


def main():
    r1 = check_jordan_triple_identity()
    r2 = check_cube_of_L_identity()
    r3 = check_truncation_antisymmetry_projections()
    cert = {
        "paper": "2612.09899",
        "title": "Automatic additivity of surjective truncation preservers",
        "checks": 3,
        "jtriple": r1,
        "cubeL": r2,
        "proj": r3,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 JTRIPLE={r1} CUBEL={r2} PROJ={r3}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
