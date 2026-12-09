#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10331 (SignedPrecisionDiminishingReturns)."""

from fractions import Fraction
import hashlib
import json


def schur_trace_inv_2x2(a: Fraction, b: Fraction, c: Fraction, subset: tuple) -> Fraction:
    """E_Q(A) = tr(Q[A^c, A^c]^{-1}) for 2x2 PD Q = [[a, c], [c, b]]."""
    det = a * b - c * c
    assert a > 0 and b > 0 and det > 0
    if subset == ():
        return (a + b) / det
    if subset == (0,):
        return Fraction(1, 1) / b
    if subset == (1,):
        return Fraction(1, 1) / a
    return Fraction(0, 1)


def gain(a: Fraction, b: Fraction, c: Fraction, subset: tuple) -> Fraction:
    """Marginal variance reduction g(A) = E_Q(empty) - E_Q(A)."""
    return schur_trace_inv_2x2(a, b, c, ()) - schur_trace_inv_2x2(a, b, c, subset)


def check_supermodular_contrast_and_excess() -> dict:
    # Check 1: Exact Delta_{0,1} E(empty) = c^2*(a+b) / (a*b*(a*b - c^2)) >= 0
    # Wait: g({0,1}) - g({0}) - g({1}) = E(empty) - E(0) - E(1) + 0?
    # Note g(S) = E(empty) - E(S), so g(0)+g(1)-g(0,1) = Delta_{0,1} E(empty)!
    # Let's verify exact identity: E(empty) - E(0) - E(1) + E({0,1}) == c^2 * (a + b) / (a * b * (a * b - c^2))
    a, b, c = Fraction(3, 1), Fraction(4, 1), Fraction(1, 1)
    det = a * b - c * c
    assert det == Fraction(11, 1)
    delta_e = (
        schur_trace_inv_2x2(a, b, c, ())
        - schur_trace_inv_2x2(a, b, c, (0,))
        - schur_trace_inv_2x2(a, b, c, (1,))
        + schur_trace_inv_2x2(a, b, c, (0, 1))
    )
    closed = (c * c * (a + b)) / (a * b * det)
    # (7/11) - 1/4 - 1/3 = 7/11 - 7/12 = 7/132
    assert delta_e == closed == Fraction(7, 132) >= 0
    # Signed excess (g({0,1}) - g_0 - g_1)_+ / (g_0 + g_1) == 0 here because submodular (g(0,1) <= g_0 + g_1):
    g0, g1, g01 = gain(a, b, c, (0,)), gain(a, b, c, (1,)), gain(a, b, c, (0, 1))
    assert g0 + g1 - g01 == delta_e
    return {"delta_e": str(delta_e), "g01": str(g01)}


def check_diagonal_dominance_margin() -> dict:
    # Check 2: Relative diagonal dominance margin eq:margin Q_ii >= (1 + delta) * sum_{j != i} |Q_ij|
    q = [
        [Fraction(3, 1), Fraction(1, 1), Fraction(1, 2)],
        [Fraction(1, 1), Fraction(4, 1), Fraction(-1, 1)],
        [Fraction(1, 2), Fraction(-1, 1), Fraction(3, 1)],
    ]
    delta = Fraction(1, 2)
    for i in range(3):
        off = sum(abs(q[i][j]) for j in range(3) if j != i)
        assert q[i][i] >= (Fraction(1, 1) + delta) * off
    return {"margin_delta": str(delta)}


def check_diminishing_returns_noisy_gain() -> dict:
    # Check 3: C(d) = (Q + diag(d))^{-1}, F_w(d) diminishing returns in d for scalar PD Q=q0
    q0 = Fraction(3, 1)
    w = Fraction(2, 1)
    def f_w(d):
        return w * (Fraction(1, 1) / q0 - Fraction(1, 1) / (q0 + d))
    tau = Fraction(1, 1)
    d_lo, d_hi = Fraction(1, 2), Fraction(2, 1)
    marg_lo = f_w(d_lo + tau) - f_w(d_lo)
    marg_hi = f_w(d_hi + tau) - f_w(d_hi)
    assert marg_lo > marg_hi > Fraction(0, 1)
    return {"marg_lo": str(marg_lo), "marg_hi": str(marg_hi)}


def main() -> None:
    c1 = check_supermodular_contrast_and_excess()
    c2 = check_diagonal_dominance_margin()
    c3 = check_diminishing_returns_noisy_gain()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
