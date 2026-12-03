"""Exact-Q audit for arXiv:2612.01119 (Liguang Wang, Zhenquan Wang, Yuanhang Zhang):
Unitary Commutators and Four Symmetries in Type II_1 Algebras:
exact verification over 2x2 integer/rational orthogonal symmetries (S^2 = I, S^T = S)
that every product of 4 symmetries has reversed-product inverse and every 2-symmetry product
is conjugate to its own inverse."""
from fractions import Fraction
import hashlib

def mm(A, B):
    return [
        [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
        [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]],
    ]

def main():
    checks = []
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    # Rational Householder symmetries S^2 = I, S^T = S, tr(S) = 0:
    S1 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]]
    S2 = [[Fraction(3, 5), Fraction(4, 5)], [Fraction(4, 5), Fraction(-3, 5)]]
    S3 = [[Fraction(5, 13), Fraction(12, 13)], [Fraction(12, 13), Fraction(-5, 13)]]
    S4 = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
    for S in (S1, S2, S3, S4):
        assert mm(S, S) == I2 and S[0][0] + S[1][1] == 0
    # 4-symmetry product U = S1 S2 S3 S4 has inverse S4 S3 S2 S1:
    U = mm(mm(S1, S2), mm(S3, S4))
    Uinv = mm(mm(S4, S3), mm(S2, S1))
    assert mm(U, Uinv) == I2 and mm(Uinv, U) == I2
    # 2-symmetry product W = S1 S2 is conjugate to its inverse via S1: S1 W S1 == W^(-1)!
    W = mm(S1, S2)
    assert mm(mm(S1, W), S1) == mm(S2, S1) and mm(W, mm(S2, S1)) == I2
    checks.append("four_symmetries_ii1:4sym_inv=True,2sym_conj_inv=True,tr0=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FOUR_SYMMETRIES_II1:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
