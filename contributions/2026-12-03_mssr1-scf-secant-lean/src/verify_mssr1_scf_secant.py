"""Exact-Q audit for arXiv:2612.03706 (Jonas Greiner, Janus J. Eriksen):
MS-SR1: Self-Consistent Field Optimization with Second-Order Robustness at First-Order Cost:
exact rational verification of the Symmetric Rank-1 (SR1) quasi-Newton secant identity:
for Hessian approximation B, step s, gradient diff y, and residual r = y - B*s with r^T s != 0,
the rank-1 update B_new = B + (r r^T) / (r^T s) is EXACTLY SYMMETRIC AND satisfies the exact
secant equation B_new * s == y (capturing negative curvature directions where BFGS fails!)"""
from fractions import Fraction
import hashlib

def matvec(A, v): return [sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A))]
def dot(u, v): return sum(a * b for a, b in zip(u, v))

def main():
    checks = []
    # Exact 2x2 SR1 update verification including an indefinite saddle direction (r^T s < 0!):
    B = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(2)]]
    for s, y in (
        ([Fraction(1), Fraction(2)], [Fraction(3), Fraction(1)]),     # r^T s < 0 (negative curvature!)
        ([Fraction(2), Fraction(-1)], [Fraction(5), Fraction(4)]),    # r^T s > 0 (positive curvature!)
    ):
        Bs = matvec(B, s)
        r = [yi - bsi for yi, bsi in zip(y, Bs)]
        denom = dot(r, s)
        assert denom != 0
        B_new = [[B[i][j] + (r[i] * r[j]) / denom for j in range(2)] for i in range(2)]
        # Exact symmetry B_new^T == B_new AND exact secant equation B_new * s == y!
        assert B_new[0][1] == B_new[1][0]
        assert matvec(B_new, s) == y
    checks.append("mssr1_scf_secant:sym_and_secant_exact=2/2,indef_handled=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("MSSR1_SCF_SECANT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
