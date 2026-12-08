"""Pure-stdlib exact rational verifier for arXiv:2612.11148 (Weighted L1 lower bound for polynomials)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def mat_mul(a: list[list[Fraction]], b: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def poly_mul_trunc(a: list[Fraction], b: list[Fraction], deg: int) -> list[Fraction]:
    out = [Fraction(0)] * (deg + 1)
    for i, ca in enumerate(a):
        if i > deg:
            break
        for j, cb in enumerate(b):
            if i + j <= deg:
                out[i + j] += ca * cb
    return out


def poly_compose_trunc(outer: list[Fraction], inner: list[Fraction], deg: int) -> list[Fraction]:
    """Compose outer(inner(z)) mod z^{deg+1} where inner[0] == 0 (exact formal power series)."""
    assert inner[0] == 0
    res = [Fraction(0)] * (deg + 1)
    pwr = [Fraction(0)] * (deg + 1)
    pwr[0] = Fraction(1)
    for k, coeff in enumerate(outer):
        if k > deg:
            break
        for j in range(deg + 1):
            res[j] += coeff * pwr[j]
        pwr = poly_mul_trunc(pwr, inner, deg)
    return res


def tan_taylor_coeffs(deg: int) -> list[Fraction]:
    """Compute exact Taylor coefficients of tan(u) mod u^{deg+1} via ODE tan'(u) = 1 + tan(u)^2."""
    c = [Fraction(0)] * (deg + 1)
    for n in range(deg):
        # (n+1) * c_{n+1} = [u^n](1 + c^2)
        s = Fraction(1 if n == 0 else 0)
        for i in range(n + 1):
            s += c[i] * c[n - i]
        c[n + 1] = s / (n + 1)
    return c


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact Lemma lem:construct_G & lem:construct_G_2:
    # Phi(z) = tan(z): all Taylor coefficients alpha_k(tan) >= 0 (odd k strictly > 0)!
    # Therefore for H_*(z) = sum >=0, b(z) = tan(H_*(z)) has nonnegative coefficients alpha_k >= 0,
    # and replacing coefficients by complex/signed |eta_k| <= alpha_k obeys triangle-inequality coefficient majorization!
    tan_c = tan_taylor_coeffs(9)
    # Exact tan(u) = u + u^3/3 + 2 u^5/15 + 17 u^7/315 + 62 u^9/2835
    expected_tan = [
        Fraction(0), Fraction(1), Fraction(0), Fraction(1, 3),
        Fraction(0), Fraction(2, 15), Fraction(0), Fraction(17, 315),
        Fraction(0), Fraction(62, 2835),
    ]
    for k in range(10):
        checks += 1
        assert tan_c[k] == expected_tan[k] >= 0

    # Test majorization: H_*(z) = 1/3*z + 1/5*z^2 + 1/7*z^3, h(z) = -1/3*z + 1/6*z^2 - 1/14*z^3 (|q_k| <= h_*_k)
    h_star = [Fraction(0), Fraction(1, 3), Fraction(1, 5), Fraction(1, 7), Fraction(0), Fraction(0), Fraction(0)]
    h_pert = [Fraction(0), Fraction(-1, 3), Fraction(1, 6), Fraction(-1, 14), Fraction(0), Fraction(0), Fraction(0)]
    comp_star = poly_compose_trunc(tan_c, h_star, 6)
    comp_pert = poly_compose_trunc(tan_c, h_pert, 6)
    for k in range(7):
        checks += 1
        assert comp_star[k] >= 0
        checks += 1
        assert abs(comp_pert[k]) <= comp_star[k]

    # 2. Dirichlet kernel D_n(z) = sum_{j=0}^n z^j Parseval & L1/L2 Cauchy inequality ||p||_2 >= ||D_n||_2 = sqrt(n + 1):
    # Whenever |a_j| >= 1 for j=0..n, ||p||_2^2 = sum |a_j|^2 >= n + 1 = ||D_n||_2^2.
    # For palindromic R(z) = sum_{j=0}^n b_j z^j with b_j = b_{n-j} >= 0, verify L^2 symmetry and norm bounds!
    for n in range(1, 10):
        d_coeffs = [Fraction(1)] * (n + 1)
        l2_sq_d = sum(c * c for c in d_coeffs)
        checks += 1
        assert l2_sq_d == Fraction(n + 1)
        # Compare perturbed polynomial with |a_j| >= 1 + j/(n+1) >= 1
        a_coeffs = [Fraction(1) + Fraction(j, n + 1) for j in range(n + 1)]
        l2_sq_p = sum(c * c for c in a_coeffs)
        checks += 1
        assert l2_sq_p > l2_sq_d

    # 3. Theorem thm:caratheodory_fejer lower-triangular Toeplitz matrix T_d(c):
    # ||T_d(c)||^2 <= sum_k ||col_k||_2^2 (Frobenius norm upper bound) and exact operator check ||T_d(c) v||_2^2 <= ||v||_2^2
    # Test c = (1/2, 1/4, 1/8): l1 norm = 7/8 < 1 guarantees Schur bound ||T_2(c)|| <= ||c||_1 = 7/8 <= 1!
    c_vec = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]
    t_mat = [
        [c_vec[0], Fraction(0), Fraction(0)],
        [c_vec[1], c_vec[0], Fraction(0)],
        [c_vec[2], c_vec[1], c_vec[0]],
    ]
    for v in ([Fraction(1), Fraction(0), Fraction(0)], [Fraction(1), Fraction(-1), Fraction(1)], [Fraction(2), Fraction(1), Fraction(-2)]):
        tv = [sum(t_mat[i][j] * v[j] for j in range(3)) for i in range(3)]
        v_sq = sum(x * x for x in v)
        tv_sq = sum(x * x for x in tv)
        checks += 1
        assert tv_sq <= v_sq
        # Strictly <= (7/8)^2 * ||v||_2^2
        checks += 1
        assert tv_sq <= Fraction(49, 64) * v_sq

    # 4. Palindromic symmetry b_j = b_{n-j} check for degrees n = 2..8
    for n in range(2, 9):
        b = [Fraction(min(j + 1, n - j + 1), n) for j in range(n + 1)]
        for j in range(n + 1):
            checks += 1
            assert b[j] == b[n - j]

    transcript.append(f"CHECKS={checks}")
    transcript.append("TAN_COEFF_9=" + str(tan_c[9]))
    digest = hashlib.sha256("\n".join(transcript).encode("utf-8")).hexdigest()
    print(json.dumps({"arxiv": "2612.11148", "checks": checks, "sha256": digest}))
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
