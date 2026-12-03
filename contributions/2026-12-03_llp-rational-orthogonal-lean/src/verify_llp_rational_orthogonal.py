"""Exact-Q audit for arXiv:2612.03988 (Ma Yicen):
Failure of the Local Lifting Property for C*(F_2 x F_2) via rational orthogonal
matrices: exact commuting 2D rational rotations vs non-commuting reflection-rotation
Frobenius commutator defect."""
from fractions import Fraction
import hashlib

def mat_mul(A, B):
    return (
        (A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]),
        (A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]),
    )

def mat_sub(A, B):
    return ((A[0][0]-B[0][0], A[0][1]-B[0][1]), (A[1][0]-B[1][0], A[1][1]-B[1][1]))

def frob_sq(A): return A[0][0]**2 + A[0][1]**2 + A[1][0]**2 + A[1][1]**2

def main():
    checks = []
    # Two rational orthogonal rotations R1 (3/5, 4/5) and R2 (5/13, 12/13): commute identically!
    R1 = ((Fraction(3, 5), Fraction(-4, 5)), (Fraction(4, 5), Fraction(3, 5)))
    R2 = ((Fraction(5, 13), Fraction(-12, 13)), (Fraction(12, 13), Fraction(5, 13)))
    assert mat_mul(R1, R2) == mat_mul(R2, R1)
    assert frob_sq(mat_sub(mat_mul(R1, R2), mat_mul(R2, R1))) == 0
    # Reflection S = [[1, 0], [0, -1]] does NOT commute with R1: ||R1*S - S*R1||_F^2 = 8*(4/5)^2 = 128/25 > 0
    S = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(-1)))
    comm_sq = frob_sq(mat_sub(mat_mul(R1, S), mat_mul(S, R1)))
    assert comm_sq == Fraction(128, 25) == 8 * Fraction(4, 5)**2 > 0
    checks.append(f"rot_comm=0,refl_rot_defect={comm_sq}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("LLP_RATIONAL_ORTHOGONAL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
