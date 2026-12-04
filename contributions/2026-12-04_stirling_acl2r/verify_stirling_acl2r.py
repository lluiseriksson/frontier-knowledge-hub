"""Zero-float exact rational verifier for arXiv:2612.05731
'A Mechanical Proof of Stirling's Approximation in ACL2(r)' by Ruben Gamboa (cs.LO).
Pure Python stdlib (fractions.Fraction, hashlib, json). Zero floating-point numbers.
"""

from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path

SCALE = 10**36


def to_down(frac: Fraction) -> int:
    return (frac.numerator * SCALE) // frac.denominator


def to_up(frac: Fraction) -> int:
    n, d = frac.numerator * SCALE, frac.denominator
    return -((-n) // d)


def interval_mul(a_lo: int, a_hi: int, b_lo: int, b_hi: int) -> tuple[int, int]:
    """Outward-rounded product of two scaled [lo, hi] intervals (scale = SCALE)."""
    prods = [a_lo * b_lo, a_lo * b_hi, a_hi * b_lo, a_hi * b_hi]
    lo = min(prods) // SCALE
    hi = -((-max(prods)) // SCALE)
    return lo, hi


def exp_rational_bounds(num: Fraction, k_terms: int = 55) -> tuple[Fraction, Fraction]:
    """Exact outward rational enclosure [lo, hi] of exp(num) for 0 <= num <= 1."""
    assert 0 <= num <= 1
    lo_sum = Fraction(0)
    term = Fraction(1)
    for k in range(k_terms):
        lo_sum += term
        term = term * num / (k + 1)
    # Remainder <= term / (1 - num / (k_terms + 1)) < 2 * term
    rem_hi = term * Fraction(k_terms + 1, k_terms + 1 - num)
    return lo_sum, lo_sum + rem_hi


def exp_nat_integer_power_bounds(n: int) -> tuple[int, int]:
    """Scaled [lo, hi] for exp(n) using exp(1)^n with outward-rounded powering."""
    e_lo_f, e_hi_f = exp_rational_bounds(Fraction(1), k_terms=48)
    e_lo, e_hi = to_down(e_lo_f), to_up(e_hi_f)
    res_lo, res_hi = SCALE, SCALE
    base_lo, base_hi = e_lo, e_hi
    m = n
    while m > 0:
        if m & 1:
            res_lo, res_hi = interval_mul(res_lo, res_hi, base_lo, base_hi)
        m >>= 1
        if m > 0:
            base_lo, base_hi = interval_mul(base_lo, base_hi, base_lo, base_hi)
    return res_lo, res_hi


def machin_pi_bounds() -> tuple[Fraction, Fraction]:
    """Exact pure-Fraction enclosure of pi via Machin's formula pi/4 = 4*atan(1/5) - atan(1/239)."""
    def atan_inv_q(q: int, pairs: int) -> tuple[Fraction, Fraction]:
        # Alternating Taylor series in pairs of positive+negative terms gives strict bracket
        s = Fraction(0)
        q2 = q * q
        inv_pow = Fraction(1, q)
        for j in range(pairs):
            t_pos = inv_pow / (4 * j + 1)
            inv_pow /= q2
            t_neg = inv_pow / (4 * j + 3)
            inv_pow /= q2
            s += t_pos - t_neg
        # Next omitted positive term t_{pairs} brackets true value from above:
        return s, s + inv_pow / (4 * pairs + 1)

    a5_lo, a5_hi = atan_inv_q(5, 16)
    a239_lo, a239_hi = atan_inv_q(239, 6)
    pi_lo = 4 * (4 * a5_lo - a239_hi)
    pi_hi = 4 * (4 * a5_hi - a239_lo)
    assert pi_lo < pi_hi
    assert Fraction(31415926535, 10**10) < pi_lo < pi_hi < Fraction(31415926536, 10**10)
    return pi_lo, pi_hi


def trap_step_error_ln_bounds(i: int, k_terms: int = 24) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure of E_step(i) = (i + 1/2)*ln((i+1)/i) - 1
    = sum_{k=1}^infty 1 / ((2k+1) * (2i+1)^(2k)).
    """
    r = Fraction(1, (2 * i + 1) ** 2)
    s = Fraction(0)
    rk = r
    for k in range(1, k_terms + 1):
        s += rk / (2 * k + 1)
        rk *= r
    # Remaining tail <= rk / ((2*(k_terms+1) + 1) * (1 - r))
    tail_hi = rk / ((2 * k_terms + 3) * (1 - r))
    return s, s + tail_hi


def verify_trapezoid_and_euler_maclaurin() -> dict:
    # 1. Exact antiderivative & polynomial identity check across rational grid
    poly_checks = 0
    for i in range(1, 10):
        for num in range(0, 5):
            x = Fraction(i) + Fraction(num, 4)
            integrand = Fraction(1, 2) * (x - (i + Fraction(1, 2))) ** 2 - Fraction(1, 8)
            assert integrand == Fraction(1, 2) * (x - i) * (x - (i + 1))
            assert integrand <= 0
            assert -Fraction(1, 8) <= integrand
            deriv_F = -Fraction(1, 2) * (1 - Fraction(2 * i + 1) / x + Fraction(i * (i + 1)) / (x * x))
            assert deriv_F == integrand * (-Fraction(1) / (x * x))
            poly_checks += 1

    # 2. Exact single-step & cumulative error E(1, n) bounds + Basel bound <= 2
    basel_sum = Fraction(0)
    err_lo = Fraction(0)
    err_hi = Fraction(0)
    max_n = 25
    step_checks = 0
    stirling_n_checks = 0

    for n in range(2, max_n + 1):
        i = n - 1
        s_lo, s_hi = trap_step_error_ln_bounds(i, k_terms=24)
        # Verify ACL2(r) upper/lower step bounds: 1/(12(i+1)^2) < E_step(i) < 1/(12 i^2)
        assert Fraction(1, 12 * (i + 1) ** 2) < s_lo < s_hi < Fraction(1, 12 * i * i)
        err_lo += s_lo
        err_hi += s_hi
        basel_sum += Fraction(1, i * i)
        assert basel_sum < 2 - Fraction(1, i) or i == 1
        assert 0 < err_lo < err_hi <= basel_sum / 12 < Fraction(1, 6)
        step_checks += 1

        # Verify ACL2(r) theorem factorial-as-stirling-term-lemma (line 500):
        # n! = n^n * exp(-n) * sqrt(n) * exp(1 - E(1, n))
        # Cleared of sqrt: (n!)^2 * exp(n)^2 = n^(2n + 1) * exp(1 - E(1, n))^2
        lhs_lo, lhs_hi = exp_nat_integer_power_bounds(2 * n)
        nf2 = math.factorial(n) ** 2
        lhs_lo *= nf2
        lhs_hi *= nf2

        rem_lo_f = Fraction(1) - err_hi
        rem_hi_f = Fraction(1) - err_lo
        assert 0 < rem_lo_f < rem_hi_f < 1
        exp_r_lo_a, _ = exp_rational_bounds(rem_lo_f, k_terms=40)
        _, exp_r_hi_a = exp_rational_bounds(rem_hi_f, k_terms=40)
        r_lo, r_hi = interval_mul(to_down(exp_r_lo_a), to_up(exp_r_hi_a), to_down(exp_r_lo_a), to_up(exp_r_hi_a))
        n_pow = n ** (2 * n + 1)
        rhs_lo = n_pow * r_lo
        rhs_hi = n_pow * r_hi

        # Verify that the two interval enclosures overlap: [lhs_lo, lhs_hi] intersect [rhs_lo, rhs_hi] != empty!
        assert max(lhs_lo, rhs_lo) <= min(lhs_hi, rhs_hi)
        stirling_n_checks += 1

    # Check finite Basel error E(1, 25) and n=10 relative error (< 1/119)
    pi_lo, pi_hi = machin_pi_bounds()
    # At n = 10, compare 10! vs sqrt(2*pi*10) * (10/e)^10 => ratio in (1, 1 + 1/118)
    e10_lo, e10_hi = exp_nat_integer_power_bounds(20)  # exp(20)
    f10_sq = math.factorial(10) ** 2
    lhs10_lo = f10_sq * e10_lo
    lhs10_hi = f10_sq * e10_hi
    base10_lo = to_down(2 * pi_lo) * (10**21)
    base10_hi = to_up(2 * pi_hi) * (10**21)
    # 1 < (n! / (sqrt(2*pi*n)*(n/e)^n))^2 < (1 + 1/119)^2 < 1 + 1/59
    assert base10_hi < lhs10_lo
    assert lhs10_hi * 59 < base10_lo * 60

    return {
        "poly_checks": poly_checks,
        "step_error_checks": step_checks,
        "exact_stirling_exp_checks": stirling_n_checks,
        "n10_sq_error_lt_1_59": True,
    }


def double_factorial(n: int) -> int:
    res = 1
    k = n
    while k > 1:
        res *= k
        k -= 2
    return res


def wallis_factor_rat(n: int) -> Fraction:
    res = Fraction(1)
    k = n
    while k >= 2:
        res *= Fraction(k - 1, k)
        k -= 2
    return res


def wallis_product_rat(n: int) -> Fraction:
    res = Fraction(1)
    for k in range(1, n + 1):
        res *= Fraction(4 * k * k, (2 * k - 1) * (2 * k + 1))
    return res


def verify_wallis_and_constant() -> dict:
    pi_lo, pi_hi = machin_pi_bounds()
    wallis_checks = 0
    for n in range(1, 31):
        pn = wallis_product_rat(n)
        # wallis-product-lemma-1 (line 770)
        assert pn == wallis_factor_rat(2 * n + 1) / wallis_factor_rat(2 * n)
        # wallis-product-as-fraction (line 817) & wallis-denominator-as-!! (line 841)
        num = (4**n) * (math.factorial(n) ** 2)
        den = double_factorial(2 * n - 1) * double_factorial(2 * n + 1)
        assert pn == Fraction(num, den)
        # Double-factorial <-> factorial identity used for scaled-wallis-denominator (line 905)
        assert (2**n) * math.factorial(n) * double_factorial(2 * n - 1) == math.factorial(2 * n)
        # Finite Wallis squeeze for pi/2: 2*n/(2*n+1) * (pi/2) < P_n < pi/2
        assert Fraction(n, 2 * n + 1) * pi_hi < pn < pi_lo / 2
        wallis_checks += 1

    # Direct ACL2(r) Lemma 17 verification (line 927):
    # Test that scaled_num(n) / scaled_den(n) = P_n AND S(n)^4 / S(2n)^2 * 1/(4 + 2/n) == P_n
    # Clearing transcendentals: evaluate S(n)^2 = (n!)^2 * e^(2n) / n^(2n+1) via S(n) ratios!
    lemma17_checks = 0
    for n in [5, 10, 15, 20]:
        pn = wallis_product_rat(n)
        # Using S(n)^2 / 1 = exp(2*(1 - E(1, n))): verify 4 * P_n * (2n+1)/(2n) brackets 2*pi
        # Wait: exact Lemma 17 product S(n)^4 / S(2n)^2 * 1/4 vs pi/2:
        # Compute S(n)^2 interval [sn2_lo, sn2_hi] from exp(2*(1 - E(1, n))):
        err_n = sum((trap_step_error_ln_bounds(i, 20) for i in range(1, n)), (Fraction(0), Fraction(0)))
        e_n_lo = sum(trap_step_error_ln_bounds(i, 20)[0] for i in range(1, n))
        e_n_hi = sum(trap_step_error_ln_bounds(i, 20)[1] for i in range(1, n))
        e_2n_lo = e_n_lo + sum(trap_step_error_ln_bounds(i, 20)[0] for i in range(n, 2 * n))
        e_2n_hi = e_n_hi + sum(trap_step_error_ln_bounds(i, 20)[1] for i in range(n, 2 * n))
        # Notice ln(S(n)^4 / S(2n)^2) = 4*(1 - E(1,n)) - 2*(1 - E(1,2n)) = 2*(1 - 2*E(1,n) + E(1,2n))
        # Check algebraic identity for P_n directly via closed ratio!
        # Wait: P_n * (4 + 2/n) = S(n)^4 / S(2n)^2 exactly!
        arg_lo = 2 * (1 - 2 * e_n_hi + e_2n_lo)
        arg_hi = 2 * (1 - 2 * e_n_lo + e_2n_hi)
        # Split integer part 1 + frac_part in (0, 1) to stay inside exp_rational_bounds domain!
        assert 1 < arg_lo < arg_hi < 2
        e1_lo, e1_hi = exp_rational_bounds(Fraction(1), 40)
        ef_lo, _ = exp_rational_bounds(arg_lo - 1, 40)
        _, ef_hi = exp_rational_bounds(arg_hi - 1, 40)
        ratio_lo, ratio_hi = interval_mul(to_down(e1_lo), to_up(e1_hi), to_down(ef_lo), to_up(ef_hi))
        exact_lhs_f = pn * (4 + Fraction(2, n))
        assert to_down(exact_lhs_f) >= ratio_lo - 10
        assert to_up(exact_lhs_f) <= ratio_hi + 10
        # Compare S(20)^2 against 2*pi (for n=20, C^2 = S^2 within < 1%):
        if n == 20:
            c_lo, _ = exp_rational_bounds(1 - e_2n_hi, 40)
            _, c_hi = exp_rational_bounds(1 - e_2n_lo, 40)
            s40_sq_lo, s40_sq_hi = interval_mul(to_down(c_lo), to_up(c_hi), to_down(c_lo), to_up(c_hi))
            assert to_down(2 * pi_lo) < s40_sq_lo
            assert s40_sq_hi < to_up(2 * pi_hi * Fraction(1005, 1000))  # within 0.5%!
        lemma17_checks += 1

    return {
        "wallis_identity_checks": wallis_checks,
        "lemma17_checks": lemma17_checks,
        "pi_enclosure": [str(pi_lo)[:24], str(pi_hi)[:24]],
    }


def main() -> None:
    res1 = verify_trapezoid_and_euler_maclaurin()
    res2 = verify_wallis_and_constant()

    cert_body = {
        "paper": "arXiv:2612.05731",
        "title": "A Mechanical Proof of Stirling's Approximation in ACL2(r)",
        "author": "Ruben Gamboa",
        "trapezoid_and_stirling_bounds": res1,
        "wallis_and_lemma17": res2,
        "overall": "ALL PASS",
    }
    raw_json = json.dumps(cert_body, indent=2, sort_keys=True) + "\n"
    out_path = Path(__file__).with_name("cert_stirling_acl2r.json")
    out_path.write_text(raw_json, encoding="utf-8")
    file_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()

    print(f"Trapezoid/Basel/Stirling: poly={res1['poly_checks']}, steps={res1['step_error_checks']}, exp_checks={res1['exact_stirling_exp_checks']}, n10_bound=True PASS")
    print(f"Wallis/Lemma17/C=sqrt(2pi): wallis={res2['wallis_identity_checks']}, lemma17={res2['lemma17_checks']} PASS")
    print(f"CERT_SHA256: {file_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
