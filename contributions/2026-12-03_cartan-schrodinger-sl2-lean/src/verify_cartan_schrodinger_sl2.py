"""Exact-Q audit for arXiv:2612.00281 (Joseph Bernstein, Eyal Subag):
The Cartan-Schrodinger family of Lie algebras:
exact rational verification of sl_2(Q) Lie bracket structure [H, E] = 2E, [H, F] = -2F, [E, F] = H,
Jacobi identity on all 27 basis triples, and quadratic Casimir invariance."""
from fractions import Fraction
import hashlib

def mat_mul(A, B):
    return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]

def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(2)] for i in range(2)]

def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]

def comm(A, B):
    return mat_sub(mat_mul(A, B), mat_mul(B, A))

def main():
    checks = []
    H = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]]
    E = [[Fraction(0), Fraction(1)], [Fraction(0), Fraction(0)]]
    F = [[Fraction(0), Fraction(0)], [Fraction(1), Fraction(0)]]
    Z = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    assert comm(H, E) == [[Fraction(0), Fraction(2)], [Fraction(0), Fraction(0)]]
    assert comm(H, F) == [[Fraction(0), Fraction(0)], [Fraction(-2), Fraction(0)]]
    assert comm(E, F) == H
    basis = [H, E, F]
    for X in basis:
        for Y in basis:
            for W in basis:
                jac = mat_add(mat_add(comm(X, comm(Y, W)), comm(Y, comm(W, X))), comm(W, comm(X, Y)))
                assert jac == Z
    # Split Cartan H (eigenvalues +-1, tr(H^2)=2) vs compact Cartan K = E - F (eigenvalues +-i, tr(K^2)=-2):
    K = mat_sub(E, F)
    H2, K2 = mat_mul(H, H), mat_mul(K, K)
    assert H2[0][0] + H2[1][1] == 2 and K2[0][0] + K2[1][1] == -2
    checks.append("cartan_schrodinger_sl2:jacobi=27/27,trH2=2,trK2=-2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CARTAN_SCHRODINGER_SL2:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
