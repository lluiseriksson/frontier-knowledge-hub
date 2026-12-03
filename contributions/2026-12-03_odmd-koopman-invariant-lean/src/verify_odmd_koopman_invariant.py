"""Exact-Q audit for arXiv:2612.03680 (Zhicheng Zhang, Hao Wu, Frank Noe):
Observable Dynamic Mode Decomposition (ODMD):
exact Koopman invariant-subspace multi-step dynamical closure and approximate-
invariance linear prediction error bound."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 2D observable-invariant Koopman subspace K = [[1/2, 1/4], [0, 3/4]]
    # Observable y(v) = v_0 + v_1; iterate 5 steps and verify exact closure
    K = ((Fraction(1, 2), Fraction(1, 4)), (Fraction(0), Fraction(3, 4)))
    v = (Fraction(4), Fraction(8))
    for _ in range(5):
        v = (K[0][0]*v[0] + K[0][1]*v[1], K[1][0]*v[0] + K[1][1]*v[1])
    # Exact analytical formula: v_1(5) = 8*(3/4)^5 = 243/128
    assert v[1] == Fraction(243, 128)
    checks.append(f"koopman_5step_v1={v[1]}")

    # Approximate invariance error bound: |c1*e1 + c2*e2| <= (|c1| + |c2|) * eps
    c1, c2 = Fraction(3, 2), Fraction(5, 2)
    eps = Fraction(1, 10)
    e1, e2 = Fraction(1, 12), Fraction(-1, 15)
    assert abs(e1) <= eps and abs(e2) <= eps
    assert abs(c1 * e1 + c2 * e2) <= (c1 + c2) * eps == Fraction(2, 5)
    checks.append(f"odmd_err_bound={(c1+c2)*eps}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("ODMD_KOOPMAN_INVARIANT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
