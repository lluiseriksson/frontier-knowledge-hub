"""Exact-Q audit for arXiv:2612.03274 (Fu-Yuen Hsiao):
Frame dependence of transient eigenvalue excursions vs frame-invariant singular
values / Frobenius norm under orthogonal frame changes O M O^T."""
from fractions import Fraction
import hashlib

def mat_mul(A, B):
    return (
        (A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]),
        (A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]),
    )

def mat_T(A): return ((A[0][0], A[1][0]), (A[0][1], A[1][1]))
def frob_sq(A): return A[0][0]**2 + A[0][1]**2 + A[1][0]**2 + A[1][1]**2
def trace(A): return A[0][0] + A[1][1]
def det2(A): return A[0][0]*A[1][1] - A[0][1]*A[1][0]

def main():
    checks = []
    # Non-normal shear STM M = [[1, 3], [0, 1]]: eigenvalues both 1, yet ||M||_F^2 = 11 > 2!
    M = ((Fraction(1), Fraction(3)), (Fraction(0), Fraction(1)))
    O = ((Fraction(3, 5), Fraction(-4, 5)), (Fraction(4, 5), Fraction(3, 5)))
    M_rot = mat_mul(mat_mul(O, M), mat_T(O))
    assert trace(M_rot) == trace(M) == 2
    assert det2(M_rot) == det2(M) == 1
    assert frob_sq(M_rot) == frob_sq(M) == 11 > 2
    checks.append(f"orth_invariants:tr={trace(M_rot)},det={det2(M_rot)},frob2={frob_sq(M_rot)}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CONLEY_ZEHNDER_FRAME_INV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
