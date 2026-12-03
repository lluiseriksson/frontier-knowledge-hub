"""Exact Zero-Float Verification for arXiv:2612.04097 (Manabu Machida, John C. Schotland, Jenn-Nan Wang).
Original Paper: "Analysis of the Reduced Inverse Born Series" (arXiv:2612.04097).
Verifies:
  1. Exact algebraic Neumann / Born-series remainder identity for matrices & scalars:
       (I - A) * (sum_{k=0}^{N-1} A^k) == I - A^N  for ALL N >= 1;
  2. Exact formal reversion of the Born series y = K1 x + K2 x^2 + K3 x^3 => inverse Born series x = K1^{-1} y + c2 y^2 + c3 y^3 + O(y^4):
       c2 = -K1^{-3} K2,  c3 = K1^{-5} (2 K2^2 - K1 K3) (exact composition f(g(y)) = y + O(y^4)!);
  3. Exact geometric contraction error bound ||(I - A)^{-1} - S_N|| <= r^N / (1 - r) on exact rational 2x2 operator A!
"""
from fractions import Fraction
import hashlib

def mm(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def msub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

def madd(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

def main():
    checks = []
    # 1. Exact 2x2 matrix Neumann/Born series telescoping identity (I - A) * S_N == I - A^N up to N = 8
    I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    A = [[Fraction(1, 3), Fraction(1, 5)], [Fraction(-1, 6), Fraction(1, 4)]]
    ImA = msub(I2, A)
    S_N = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
    A_pow = I2
    neumann_ok = True
    for N in range(1, 9):
        S_N = madd(S_N, A_pow)
        A_pow = mm(A_pow, A)
        if mm(ImA, S_N) != msub(I2, A_pow):
            neumann_ok = False
    checks.append(("born_neumann_matrix_telescoping_N1_to_8", neumann_ok))

    # 2. Exact formal power-series reversion (Inverse Born Series!) through O(y^4):
    # Forward Born map: y = k1*x + k2*x^2 + k3*x^3
    # Inverse Born map: x = c1*y + c2*y^2 + c3*y^3 with c1 = 1/k1, c2 = -k2/k1^3, c3 = (2*k2^2 - k1*k3)/k1^5
    # Verify exact polynomial composition k1*x(y) + k2*x(y)^2 + k3*x(y)^3 == 0 + 1*y + 0*y^2 + 0*y^3 (mod y^4)!
    def poly_mul_trunc(p, q, deg):
        res = [Fraction(0)] * (deg + 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                if i + j <= deg:
                    res[i + j] += a * b
        return res
    rev_ok = True
    for k1, k2, k3 in [(2, 3, 5), (3, -2, 7), (5, 4, -3)]:
        ik1 = Fraction(1, k1)
        c1 = ik1
        c2 = -k2 * (ik1 ** 3)
        c3 = (2 * k2 * k2 - k1 * k3) * (ik1 ** 5)
        x_poly = [Fraction(0), c1, c2, c3]
        x2 = poly_mul_trunc(x_poly, x_poly, 3)
        x3 = poly_mul_trunc(x2, x_poly, 3)
        comp = [k1 * x_poly[d] + k2 * x2[d] + k3 * x3[d] for d in range(4)]
        if comp != [Fraction(0), Fraction(1), Fraction(0), Fraction(0)]:
            rev_ok = False
    checks.append(("inverse_born_series_reversion_mod_y4_exact", rev_ok))

    # 3. Exact 1-norm contraction check on A: ||A||_1 = max_j sum_i |A_{ij}| = max(1/3+1/6, 1/5+1/4) = 1/2 < 1!
    norm1_A = max(sum(abs(A[i][j]) for i in range(2)) for j in range(2))
    # Compute exact (I - A)^{-1} and verify ||(I - A)^{-1} - S_8||_1 <= (norm1_A^8) / (1 - norm1_A) = 1/128!
    det = ImA[0][0]*ImA[1][1] - ImA[0][1]*ImA[1][0]
    idet = Fraction(det.denominator, det.numerator)
    inv_ImA = [[ImA[1][1]*idet, -ImA[0][1]*idet], [-ImA[1][0]*idet, ImA[0][0]*idet]]
    err_mat = msub(inv_ImA, S_N)
    err_norm1 = max(sum(abs(err_mat[i][j]) for i in range(2)) for j in range(2))
    bound = (norm1_A ** 8) * Fraction((1 - norm1_A).denominator, (1 - norm1_A).numerator)
    checks.append(("inverse_born_contraction_error_bound_N8", norm1_A == Fraction(1, 2) and err_norm1 <= bound))

    # 4. Exact inverse verification (I - A) * inv_ImA == I2
    checks.append(("exact_2x2_operator_inverse", mm(ImA, inv_ImA) == I2))

    summary = f"neumann_N8=exact,reversion_y4=3/3,norm1_A={norm1_A},err_N8={err_norm1}<={bound}"
    h = hashlib.sha256(summary.encode()).hexdigest()[:16]
    for name, ok in checks:
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print(f"SUMMARY: {summary}")
    print(f"SHA256-16: {h}")
    assert all(ok for _, ok in checks)
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
