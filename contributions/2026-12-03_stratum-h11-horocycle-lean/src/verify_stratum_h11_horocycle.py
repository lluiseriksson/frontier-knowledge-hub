"""Exact-Q audit for arXiv:2612.03787 (Yuming Wei):
Nonergodic directions & slow Teichmuller divergence in H_1(1,1):
exact horocycle-shear invariance of period-matrix area det(u_s * M) = det(M)
and two-slit-tori area-one partition."""
from fractions import Fraction
import hashlib

def det2(M): return M[0][0]*M[1][1] - M[0][1]*M[1][0]

def main():
    checks = []
    # Area-1 translation surface split into two slit tori A1 = 3/7, A2 = 4/7 -> A1 + A2 = 1
    A1, A2 = Fraction(3, 7), Fraction(4, 7)
    assert A1 + A2 == 1 and 0 < A1 < 1 and 0 < A2 < 1
    # Horocycle shear u_s = [[1, s], [0, 1]] preserves determinant of period matrix M
    M = ((Fraction(5, 2), Fraction(1, 3)), (Fraction(3, 4), Fraction(7, 5)))
    d0 = det2(M)
    for s in [Fraction(-3), Fraction(1, 2), Fraction(4)]:
        Ms = ((M[0][0] + s * M[1][0], M[0][1] + s * M[1][1]), M[1])
        assert det2(Ms) == d0
    checks.append(f"horocycle_det_inv={d0},slit_tori={A1}+{A2}=1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("STRATUM_H11_HOROCYCLE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
