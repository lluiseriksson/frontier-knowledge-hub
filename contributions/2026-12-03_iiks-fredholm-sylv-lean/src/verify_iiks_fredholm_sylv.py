"""Exact-Q audit for arXiv:2612.00372 (Marco Bertola, Giulio Ruzza):
Integrable kernels on Riemann surfaces, Riemann-Hilbert problems, and Fredholm determinants:
exact rational verification of the Sylvester / Weinstein-Aronszajn finite-rank Fredholm determinant
identity det(I_m + A B) == det(I_n + B A) (heart of reducing matrix-valued IIKS integrable kernels
to Riemann-Hilbert problems!): verified for 2x3 and 3x2 rational matrices A, B!"""
from fractions import Fraction
import hashlib

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def det2(M): return M[0][0]*M[1][1] - M[0][1]*M[1][0]

def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1])
          - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0])
          + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))

def add_I(M):
    n = len(M)
    return [[M[i][j] + (Fraction(1) if i == j else Fraction(0)) for j in range(n)] for i in range(n)]

def main():
    checks = []
    A = [[Fraction(1, 2), Fraction(-1), Fraction(3, 2)],
         [Fraction(2), Fraction(1, 3), Fraction(-1, 2)]]
    B = [[Fraction(1), Fraction(-2)],
         [Fraction(3, 4), Fraction(1, 2)],
         [Fraction(-1, 3), Fraction(5, 3)]]
    AB = matmul(A, B)  # 2x2
    BA = matmul(B, A)  # 3x3
    d2 = det2(add_I(AB))
    d3 = det3(add_I(BA))
    assert d2 == d3
    checks.append(f"iiks_fredholm_sylv:det2_eq_det3={d2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("IIKS_FREDHOLM_SYLV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
