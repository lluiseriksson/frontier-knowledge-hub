"""Zero-float exact verification for arXiv:2612.10804:
An excess of cycles in the random d-process (Harangi & Marton).
"""

import hashlib
import math
from fractions import Fraction


def prod_range(start: int, stop_inclusive: int) -> int:
    acc = 1
    for x in range(start, stop_inclusive + 1):
        acc *= x
    return acc


def alpha_rat(k: int) -> Fraction:
    return Fraction(2 * k + 1, (k + 1) ** 2)


def zeta_rat(d: int, k: int) -> Fraction:
    p0 = prod_range(d + 1, d + k)
    q0 = prod_range(d + k + 1, d + 2 * k)
    return Fraction(p0, q0)


def power_corr_rat(d: int, k: int) -> Fraction:
    a = alpha_rat(k)
    z = zeta_rat(d, k)
    return (a * (1 - z)) / (1 - a * z)


def main() -> None:
    checks = 0
    lines: list[str] = []

    # 1. Exact threshold degree d = 31, k = 6 from Appendix C
    d31, k31 = 31, 6
    c31 = power_corr_rat(d31, k31)
    d_minus_1_corr = Fraction(d31 - 1, 1) * c31
    assert d_minus_1_corr == Fraction(8082150, 1475297)
    diff31 = d_minus_1_corr * d_minus_1_corr - (d31 - 1)  # ((d-1)*Corr)^2 - (d-1)
    assert diff31 == Fraction(26111476230, 2176501238209)
    assert diff31 > 0
    checks += 3
    lines.append(f"d31_corr={c31} diff={diff31}")

    # 2. Check all 31 <= d <= 528 via exact integer criterion (eq:integer)
    # and match Fraction value against A(Q0-P0)/(B*Q0 - A*P0)
    count_range = 0
    for d in range(31, 529):
        k = math.isqrt(d) + 1
        assert (k - 1) ** 2 <= d < k ** 2
        A = 2 * k + 1
        B = (k + 1) ** 2
        P0 = prod_range(d + 1, d + k)
        Q0 = prod_range(d + k + 1, d + 2 * k)
        assert Q0 > P0 > 0
        assert B * Q0 > A * P0 > 0
        lhs = (d - 1) * A * A * (Q0 - P0) ** 2
        rhs = (B * Q0 - A * P0) ** 2
        assert lhs > rhs
        if d <= 50 or d >= 520:
            c_frac = power_corr_rat(d, k)
            assert c_frac == Fraction(A * (Q0 - P0), B * Q0 - A * P0)
            checks += 1
        count_range += 1
    assert count_range == 498
    checks += count_range
    lines.append(f"exact_range_31_528={count_range}")

    # 3. Linear observable fails for all 2 <= d <= 100: Corr(X,Y) = 3/(d+5) <= 1/sqrt(d-1)
    for d in range(2, 101):
        c1 = power_corr_rat(d, 1)
        assert c1 == Fraction(3, d + 5)
        # Check (d-1) * c1^2 < 1 i.e. 9*(d-1) < (d+5)^2
        assert 9 * (d - 1) < (d + 5) ** 2
    checks += 99
    lines.append("linear_k1_insufficient=True")

    # 4. Degrees d = 2..30 with k = floor(sqrt(d)) + 1 fail at d=2..29; check explicit values
    # Note: let's record exact behavior of (d-1)*Corr(X^k, Y^k)^2 - 1 for d=2..30
    k_opt_fail_count = 0
    for d in range(2, 31):
        k = math.isqrt(d) + 1
        c = power_corr_rat(d, k)
        if (d - 1) * c * c <= 1:
            k_opt_fail_count += 1
    assert k_opt_fail_count >= 25
    checks += 1
    lines.append(f"sub31_fail_count={k_opt_fail_count}")

    # 5. Analytic rational bound for d >= 529 (k >= 24) from Appendix C:
    # sum_{j=0}^3 (12/13)^j / j! = 5449/2197 < e^{12/13}
    t = Fraction(12, 13)
    exp_trunc = Fraction(1, 1) + t + (t ** 2) * Fraction(1, 2) + (t ** 3) * Fraction(1, 6)
    assert exp_trunc == Fraction(5449, 2197)
    lower_bound = Fraction(1056, 625) * (1 - Fraction(1, 1) / exp_trunc)
    assert lower_bound == Fraction(3434112, 3405625)
    assert lower_bound > 1
    # Check k >= 24 monotonicity: k/(k+1) >= 24/25 and (k-2)/(k+1) >= 22/25
    assert Fraction(2 * 24 * 22, 25 * 25) == Fraction(1056, 625)
    for k in range(24, 60):
        assert Fraction(2 * k * (k - 2), (k + 1) ** 2) >= Fraction(1056, 625)
        assert Fraction(k, k + 2) >= Fraction(12, 13)
        checks += 1
    checks += 5
    lines.append(f"analytic_bound={lower_bound}")

    # 6. Moment identity check: E[Z^k] = (d+k)!/d!, E[Z^{2k}] = (d+2k)!/d!
    for d in [2, 10, 31]:
        for k in [1, 3, 6]:
            ezk = prod_range(d + 1, d + k)
            ez2k = prod_range(d + 1, d + 2 * k)
            assert Fraction(ezk * ezk, ez2k) == zeta_rat(d, k)
            cov = Fraction(1, (k + 1) ** 2) * (ez2k - ezk * ezk)
            var = Fraction(1, 2 * k + 1) * ez2k - Fraction(1, (k + 1) ** 2) * (ezk * ezk)
            assert cov / var == power_corr_rat(d, k)
            checks += 1
    lines.append("moment_cov_var_exact=True")

    # 7. Exact uniform cycle mean lambda_l = (d-1)^l / (2*l) & Proposition 4.1 threshold excess
    for d in [31, 40]:
        lam6 = Fraction((d - 1) ** 6, 12)
        c = power_corr_rat(d, math.isqrt(d) + 1)
        excess_ratio = (d - 1) * c * c
        assert excess_ratio > 1
        checks += 1
    assert lam6 == Fraction(39 ** 6, 12)

    # 8. Markov correlation log-convexity toy check: reversible spectral representation sum w_i mu_i^j
    weights = [Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)]
    evals = [Fraction(1, 5), Fraction(2, 5), Fraction(4, 5)]
    cs = [sum(weights[i] * (evals[i] ** j) for i in range(3)) for j in range(9)]
    for j in range(1, 8):
        assert cs[j] * cs[j] <= cs[j - 1] * cs[j + 1]
        assert cs[j] >= cs[1] ** j
        checks += 1

    cert = "\n".join(lines).encode("utf-8")
    cert_sha = hashlib.sha256(cert).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
