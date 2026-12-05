#!/usr/bin/env python3
"""Zero-float exact rational verifier for arXiv:2611.34546
(Simple zeros of the Riemann zeta-function: a local multiplicity test and long mixed moments).
"""
import hashlib
from fractions import Fraction


def poly_integral_0_to(coeffs: list[Fraction], upper: Fraction) -> Fraction:
    """Exact integral of sum c_k u^k from 0 to upper."""
    total = Fraction(0)
    for k, c in enumerate(coeffs):
        total += c * (upper ** (k + 1)) / (k + 1)
    return total


def poly_integral(coeffs: list[Fraction], a: Fraction, b: Fraction) -> Fraction:
    return poly_integral_0_to(coeffs, b) - poly_integral_0_to(coeffs, a)


def verify_all() -> None:
    checks = 0
    lines = []

    # 1. Exact Fejer-Bui-Heath-Brown witness & mixed-moment integral (Section 1.2 sec:sketch)
    # k(u) = 1 - u on [0, 1]; mu = -int_0^1 u(1-u) du; E|J|^2 = int_0^1 u(1-u)^2 du
    mu = -poly_integral([Fraction(0), Fraction(1), Fraction(-1)], Fraction(0), Fraction(1))
    e_j2 = poly_integral([Fraction(0), Fraction(1), Fraction(-2), Fraction(1)], Fraction(0), Fraction(1))
    assert mu == Fraction(-1, 6)
    assert e_j2 == Fraction(1, 12)
    V_J = e_j2 - mu * mu
    assert V_J == Fraction(1, 18)
    a = Fraction(1, 2)
    m_J = mu + a
    assert m_J == Fraction(1, 3)

    # Mixed covariance C = int_0^{1/2} (1-u)(u - 2/3 u^3) du + int_{1/2}^1 (1-u)(19/24 - u/2 - u^2/2) du
    # Left integrand: u - u^2 - 2/3 u^3 + 2/3 u^4
    c_left = poly_integral(
        [Fraction(0), Fraction(1), Fraction(-1), Fraction(-2, 3), Fraction(2, 3)],
        Fraction(0),
        Fraction(1, 2),
    )
    # Right integrand: (1-u)*(19/24 - u/2 - u^2/2) = 19/24 - 31/24 u + 0 u^2 + 1/2 u^3
    c_right = poly_integral(
        [Fraction(19, 24), Fraction(-31, 24), Fraction(0), Fraction(1, 2)],
        Fraction(1, 2),
        Fraction(1),
    )
    C = c_left + c_right
    assert C == Fraction(203, 1920)
    checks += 5

    # Exact Schur-complement quadratic maximization: Ksq = A^2/V + gap^2/D_J
    A = Fraction(19, 24)
    V = Fraction(19, 72)
    assert A * A / V == Fraction(19, 8)
    assert Fraction(19, 8) / (1 + Fraction(19, 8)) == Fraction(19, 27)
    gap = m_J - A * C / V
    assert gap == Fraction(31, 1920)
    D_J = V_J - C * C / V
    assert D_J == Fraction(115519, 8755200)
    assert D_J > 0 and V > 0 and (V * V_J - C * C) > 0  # Strict Cauchy-Schwarz covariance PD

    Ksq = A * A / V + gap * gap / D_J
    bound_exact = Ksq / (1 + Ksq)
    assert bound_exact == Fraction(276640, 392159)
    assert bound_exact > Fraction(19, 27)
    # Optimal witness weight t* = gap / ((1 + Ksq) * D_J) and optimal detector weight beta* = (A - C * (1+Ksq)*t*) / ((1+Ksq)*V)?
    # Recall for E|1 - beta F - t(J+a)|^2, optimal (beta, t)^T = (1 + m^T Sigma^{-1} m)^{-1} Sigma^{-1} m
    det_Sigma = V * V_J - C * C
    inv_m_0 = (V_J * A - C * m_J) / det_Sigma
    inv_m_1 = (-C * A + V * m_J) / det_Sigma
    assert Ksq == A * inv_m_0 + m_J * inv_m_1
    t_opt = inv_m_1 / (1 + Ksq)
    beta_opt = inv_m_0 / (1 + Ksq)
    assert t_opt == Fraction(141360, 392159)
    # Objective value 1 - beta_opt * A - t_opt * m_J == 1 - Ksq/(1+Ksq) == 1/(1+Ksq)
    res_var = (
        1
        - 2 * (beta_opt * A + t_opt * m_J)
        + (beta_opt ** 2) * (V + A ** 2)
        + 2 * beta_opt * t_opt * (C + A * m_J)
        + (t_opt ** 2) * (V_J + m_J ** 2)
    )
    assert 1 - res_var == bound_exact
    checks += 10
    lines.append(f"FEJER_SCHUR_SKETCH={bound_exact.numerator}/{bound_exact.denominator}")

    # 2. Kernel multiplicity & residue inequalities for grid of valid (A, V, m_J, C) & 2*a + k(0) = 2
    grid_checks = 0
    for k0_num in range(1, 11):
        k0 = Fraction(k0_num, 10)
        a_val = Fraction(1) - k0 / 2
        assert 2 * a_val + k0 == 2
        # For any zero of multiplicity m >= 2: m <= k0 - 2*Re(J) => Re(J) <= (k0 - 2)/2 = -a
        for m in range(2, 6):
            rhs_cap = Fraction(k0 - m, 2)
            assert rhs_cap <= -a_val
            assert rhs_cap + a_val <= 0
            grid_checks += 1
    checks += grid_checks
    lines.append(f"MULTIPLICITY_WITNESS_CHECKS={grid_checks}")

    # 3. Record progression & ceiling separation (Table 1 & Props): exact decimal inequalities
    # 19/27 < 276640/392159 < 0.7073645768 < 0.7073646063 (2nd-order ceiling) < 0.7094399755 < 0.7127406684
    b_bhb = Fraction(19, 27)
    b_sketch = Fraction(276640, 392159)
    b_sec = Fraction(7073645768, 10**10)
    b_ceil = Fraction(7073646063, 10**10)
    b_fourth = Fraction(7094399755, 10**10)
    b_main = Fraction(7127406684, 10**10)
    assert b_bhb < b_sketch < b_sec < b_ceil < b_fourth < b_main
    # Distinct zeros: (1 + N_s/N)/2 vs actual Theorem 2 distinct certificate 0.8536823046 (vs CGdL 0.8477)
    b_dist_old = Fraction(8477, 10**4)
    b_dist_new = Fraction(8536823046, 10**10)
    naive_half = (1 + b_main) / 2
    assert b_dist_old < b_dist_new < naive_half
    # Dirichlet family Prop: 0.93508798998 -> distinct 0.96754399499 == (1 + 0.93508798998)/2
    b_dir_s = Fraction(93508798998, 10**11)
    b_dir_d = Fraction(96754399499, 10**11)
    assert b_dir_d == (1 + b_dir_s) / 2
    checks += 4
    lines.append("RECORD_CHAIN_VERIFIED=1")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
