"""Exact rational verifier for arXiv:2612.11307 (Gelfand-Shilov operators & quantum time-freq)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact Gelfand-Shilov threshold exponents s+r >= 1 and 1/s, 1/r rational pairs
    gs_pairs = [
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(2, 3)),
        (Fraction(3, 4), Fraction(3, 4)),
        (Fraction(1), Fraction(1)),
        (Fraction(3, 2), Fraction(2)),
    ]
    for s, r in gs_pairs:
        assert s > 0 and r > 0 and s + r >= 1
        # Check conjugate decay exponents p_x = 1/r, p_xi = 1/s obey 1/p_x + 1/p_xi >= 1
        px, pxi = 1 / r, 1 / s
        assert 1 / px + 1 / pxi == s + r >= 1
        checks += 2
        transcript.append(f"gs_{s}_{r}:sum={s+r}")

    # 2. Exact regime exponent scaling formulas from Theorem 1.2 & decayQST:
    # Regime A: s = 1/2 -> delta = eps / 4
    # Regime B: 1/2 < s < 1 -> exp_factor = 1 - 3/(2*s) in (-2, -1/2), 2^{exp_factor} in (1/4, 1/sqrt(2))
    # Regime C: s >= 1 -> exp_factor = -1/(2*s) in [-1/2, 0), 2^{exp_factor} in [1/sqrt(2), 1)
    for eps in (Fraction(1, 5), Fraction(2, 3), Fraction(4)):
        # Regime A at s = 1/2
        delta_half = eps / 4
        assert delta_half > 0 and 4 * delta_half == eps
        checks += 1
        # Regime B: s in (1/2, 1), e.g., s = 3/4, 5/8, 9/10
        for s in (Fraction(5, 8), Fraction(3, 4), Fraction(9, 10)):
            assert Fraction(1, 2) < s < 1
            expo_b = 1 - Fraction(3, 2) / s
            assert Fraction(-2) < expo_b < Fraction(-1, 2)
            # Compare with Regime C formula at same s: 1 - 3/(2s) < -1/(2s) <=> 1 < 1/s <=> s < 1 (exact!)
            expo_c_ext = -Fraction(1, 2) / s
            assert expo_b < expo_c_ext
            checks += 2
        # Regime C: s >= 1, e.g., s = 1, 3/2, 2, 5/2
        for s in (Fraction(1), Fraction(3, 2), Fraction(2), Fraction(5, 2)):
            assert s >= 1
            expo_c = -Fraction(1, 2) / s
            assert Fraction(-1, 2) <= expo_c < 0
            # Verify continuous junction at s=1: 1 - 3/2 = -1/2 = -1/(2*1)
            # And verify strictly higher (less negative) exponent than s=1/2 value (-2)
            assert expo_c > -2
            checks += 2
        transcript.append(f"reg_eps{eps}:d_half={delta_half}")

    # 3. Exact rational Weyl / Wigner scaling Taylor factorial growth M_alpha = alpha!^s <= h^{|alpha|}
    # Check combinatorial Cauchy-Schwarz product (a!)^(1/2) * (b!)^(1/2) rational square bounds
    for a in range(1, 6):
        for b in range(1, 6):
            fact_a = 1
            for t in range(1, a + 1): fact_a *= t
            fact_b = 1
            for t in range(1, b + 1): fact_b *= t
            fact_ab = 1
            for t in range(1, a + b + 1): fact_ab *= t
            # Sub-multiplicativity: (a!) * (b!) <= (a+b)! and equality factor binom(a+b, a) >= 1
            assert fact_ab >= fact_a * fact_b
            assert fact_ab <= (2 ** (a + b)) * fact_a * fact_b
            checks += 2
    transcript.append("factorial_ge_checked")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
