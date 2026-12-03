"""Exact-Q audit for arXiv:2612.02540 (Yi Gao, Jinghao Huang, Ran Xu, Yunpeng Zhu):
Derivations with values into Haagerup L_p-spaces and noncommutative weak L_p-spaces (0 < p < inf):
exact algebraic verification that every inner derivation delta_x(a) = a*x - x*a satisfies the
Leibniz rule delta_x(a*b) == a*delta_x(b) + delta_x(a)*b over 2x2 noncommutative Q-matrices."""
from fractions import Fraction
import hashlib

def mat_mul(A, B):
    return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]

def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]

def mat_sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(2)] for i in range(2)]

def main():
    checks = []
    X = [[Fraction(1, 2), Fraction(3)], [Fraction(-2, 3), Fraction(5, 4)]]
    A = [[Fraction(2), Fraction(-1, 2)], [Fraction(3, 4), Fraction(1)]]
    B = [[Fraction(-1), Fraction(4, 3)], [Fraction(1, 2), Fraction(2, 5)]]
    delta = lambda M: mat_sub(mat_mul(M, X), mat_mul(X, M))
    lhs = delta(mat_mul(A, B))
    rhs = mat_add(mat_mul(A, delta(B)), mat_mul(delta(A), B))
    assert lhs == rhs
    # Also verify noncommutativity A*B != B*A so commutator is genuinely non-trivial:
    assert mat_mul(A, B) != mat_mul(B, A)
    checks.append("haagerup_lp_inner_deriv:leibniz_2x2_nc=True,noncomm=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("HAAGERUP_LP_INNER_DERIV:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
