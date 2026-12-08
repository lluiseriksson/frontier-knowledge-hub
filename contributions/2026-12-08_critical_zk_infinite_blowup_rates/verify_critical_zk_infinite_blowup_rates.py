#!/usr/bin/env python3
"""Exact zero-float rational verifier for arXiv:2612.06354 (Critical 2D ZK Blow-Up Rates)."""
from fractions import Fraction
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


# 1. Exact power-law spatial exponent map A_* = nu / (2*nu - 1) and involution nu = A_* / (2*A_* - 1)
for num in range(6, 35):
    nu = Fraction(num, 10)  # nu in [0.6, 3.4] > 1/2
    ok(nu > Fraction(1, 2), "nu > 1/2")
    A_star = nu / (2 * nu - 1)
    ok(A_star > Fraction(1, 2), "A_* > 1/2 iff nu > 1/2")
    # Exact involution: A_star / (2*A_star - 1) == nu
    nu_back = A_star / (2 * A_star - 1)
    ok(nu_back == nu, "involution nu <-> A_*")
    # Strict anti-monotonicity: (2A - 1)(2nu - 1) == 1 identically!
    ok((2 * A_star - 1) * (2 * nu - 1) == 1, "EXACT hyperbola (2A_* - 1)(2*nu - 1) = 1")
    # Physical scaling check: X ~ (T-t)^{-(2*nu - 1)} and lam ~ X^{-A_*} => lam ~ (T-t)^{A_*(2*nu - 1)} = (T-t)^nu
    exp_X = 2 * nu - 1
    ok(A_star * exp_X == nu, "physical time exponent scaling consistency")

# 2. Exact ZK vs gKdV tail-matching equation eq:intro-tail-match and first-integral identity eq:intro-first-integral
for c in [Fraction(1, 2), Fraction(1), Fraction(4, 3), Fraction(3, 2), Fraction(7, 4), Fraction(2)]:
    for kappa in [Fraction(1, 2), Fraction(1), Fraction(3, 2)]:
        # Reference resonant exponent nu_* = 1/(3-c) => A_* = nu_*/(2*nu_* - 1) = 1/(c-1) when c > 1!
        if c > 1:
            nu_res = Fraction(1) / (3 - c)
            A_res = nu_res / (2 * nu_res - 1)
            ok(A_res == Fraction(1) / (c - 1), "nu_* = 1/(3-c) gives zero-tail A_* = 1/(c-1)")
            ok(A_res * (1 - (c - 1) * A_res) == 0, "tail-matching RHS vanishes at nu_*")
        # For arbitrary non-resonant nu != 1 (so A_* != 1)
        for nu in [Fraction(3, 4), Fraction(4, 5), Fraction(6, 5), Fraction(3, 2), Fraction(2)]:
            A_star = nu / (2 * nu - 1)
            ok(A_star != 1, "non-resonant A_* != 1")
            a_star = A_star * (1 - (c - 1) * A_star) / (kappa * (A_star - 1))
            # Check exact first-integral exponent simplification eq:intro-first-integral:
            # kappa*a_* + (c - 1)*A_* == (2 - c)*A_* / (A_* - 1)
            lhs_exp = kappa * a_star + (c - 1) * A_star
            rhs_exp = (2 - c) * A_star / (A_star - 1)
            ok(lhs_exp == rhs_exp, "EXACT eq:intro-first-integral exponent identity")
            # Also check matched-law cancellation in b_s + c*b^2 + kappa*(r_s + 2*b*r) bracket:
            bracket = (c - 1) * A_star**2 - A_star + kappa * a_star * (A_star - 1)
            ok(bracket == 0, "exact modulation matching bracket = 0")
            # At c = 2 (gKdV): first-integral exponent vanishes identically, and kappa*a_* + A_* == 0!
            if c == 2:
                ok(lhs_exp == 0 and kappa * a_star == -A_star, "exact gKdV zero-flux recovery at c = 2")

# 3. Flux derivative identity eq:flux-intro and resonant nu = 1 tail verification
for c in [Fraction(1), Fraction(4, 3), Fraction(3, 2), Fraction(2)]:
    for kappa in [Fraction(3, 4), Fraction(1)]:
        # Along B = b + kappa*r, B_s + 2*b*B = (2-c)*b^2:
        # Test resonant choice nu = 1 -> A_* = 1, b = lam/X, h(X) = ((2-c)/(kappa*X))*(1 + L_log)
        # Differentiate along ds = lam^{-1} dX (since X_s = lam, lam_s = -b*lam):
        # For X_s = lam, (lam/X)_s = (lam_s * X - lam * X_s)/X^2 = -(b*lam/X + lam^2/X^2)
        # Note with b = lam/X and r = ((2-c)/kappa)*(1+L)*lam/X (where dL/dX = 1/X => L_s = lam/X):
        lam = Fraction(1, 4)
        X = Fraction(10)
        b = lam / X
        lam_s = -b * lam
        X_s = lam
        b_s = (lam_s * X - lam * X_s) / (X * X)
        for L_log in [Fraction(0), Fraction(1), Fraction(2)]:
            h_X = ((2 - c) / (kappa * X)) * (1 + L_log)
            r = lam * h_X
            # h'(X) = ((2-c)/kappa) * [ -1/X^2 * (1+L_log) + 1/X * 1/X ] = -(2-c)/(kappa*X^2) * L_log
            h_prime = -(2 - c) * L_log / (kappa * X * X)
            r_s = lam_s * h_X + lam * h_prime * X_s
            lhs = b_s + c * b * b + kappa * (r_s + 2 * b * r)
            ok(lhs == 0, f"EXACT nu=1 resonant logarithmic cancellation at c={c}, L={L_log}")
            # Also check B = b + kappa*r flux law: (B_s + 2*b*B) - (2-c)*b^2 == 0!
            B = b + kappa * r
            B_s = b_s + kappa * r_s
            ok(B_s + 2 * b * B == (2 - c) * b * b, "exact eq:flux-intro along resonant branch")

# 4. Square-root endpoint obstruction algebraic check: h(X) -> -(c-1)*a/kappa != 0 when c != 1
for c in [Fraction(1, 2), Fraction(3, 2), Fraction(5, 3)]:
    for a in [Fraction(1, 2), Fraction(1), Fraction(2)]:
        for kappa in [Fraction(1), Fraction(3, 2)]:
            h_const = -(c - 1) * a / kappa
            # Constant solution of h' + a*h = -(c-1)*a^2 / kappa has h' = 0 => a*h = -(c-1)*a^2/kappa
            ok(0 + a * h_const == -(c - 1) * a * a / kappa, "square-root endpoint constant tail limit")
            ok(h_const != 0, "nonzero limit excludes L^2(R) trace whenever c != 1")

cert_payload = json.dumps({
    "arxiv": "2612.06354",
    "checks": checks,
    "module": "CriticalZkInfiniteBlowupRates",
    "slug": "critical_zk_infinite_blowup_rates",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
