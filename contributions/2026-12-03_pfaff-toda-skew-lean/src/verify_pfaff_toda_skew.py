"""Exact-Q audit for arXiv:2612.00619 (Manuel Manas):
Multiple Skew Orthogonality of Mixed Type and the Multicomponent Pfaff-Toda Hierarchy:
exact verification of the 4x4 skew-symmetric Pfaffian identity det(A) == Pf(A)^2
with Pf(A) = a01*a23 - a02*a13 + a03*a12 over exact rationals."""
from fractions import Fraction
import hashlib

def det4(M):
    # Exact Laplace expansion along row 0:
    def det3(A):
        return (A[0][0]*(A[1][1]*A[2][2] - A[1][2]*A[2][1])
                - A[0][1]*(A[1][0]*A[2][2] - A[1][2]*A[2][0])
                + A[0][2]*(A[1][0]*A[2][1] - A[1][1]*A[2][0]))
    res = Fraction(0)
    for j in range(4):
        minor = [[M[r][c] for c in range(4) if c != j] for r in range(1, 4)]
        res += (1 if j % 2 == 0 else -1) * M[0][j] * det3(minor)
    return res

def main():
    checks = []
    a01, a02, a03, a12, a13, a23 = Fraction(2), Fraction(-3), Fraction(5), Fraction(7), Fraction(-1), Fraction(4)
    A = [
        [0,    a01,  a02,  a03],
        [-a01, 0,    a12,  a13],
        [-a02, -a12, 0,    a23],
        [-a03, -a13, -a23, 0],
    ]
    pf = a01 * a23 - a02 * a13 + a03 * a12
    assert det4(A) == pf * pf == Fraction(40)**2
    checks.append(f"pfaff_toda_skew:pf4={pf},det4={pf*pf}=pf^2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PFAFF_TODA_SKEW:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
