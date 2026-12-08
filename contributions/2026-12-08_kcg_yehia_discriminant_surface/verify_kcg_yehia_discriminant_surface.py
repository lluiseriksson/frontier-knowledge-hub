#!/usr/bin/env python3
"""Exact rational (zero-float) verifier for arXiv:2612.07849 (KCGY Discriminant Surface)."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def eval_R_w_PQ(
    a: Fraction,
    c1: Fraction,
    c2: Fraction,
    c3: Fraction,
    c4: Fraction,
    lam: Fraction,
    delta: Fraction,
    f: Fraction,
    h: Fraction,
    s: Fraction,
) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    u = c1 * c1 - c2 * c2 - 4 * c3 * s
    v = 2 * (c1 * c2 - 2 * c4 * s)
    P = u * u + v * v
    Q = (s + delta) ** 2 + 2 * (s - delta) * (lam ** 2) + (lam ** 4)
    B = f + s * s - delta * delta + (s + 3 * delta) * (lam ** 2) + 2 * h * (s + delta + lam * lam)
    w = (a * a) * (c1 * c1 + c2 * c2) * (s + delta - lam * lam) - 2 * s * B
    R = (
        (a * a) * (c1 * c1 + c2 * c2) * (s + delta - lam * lam) * B
        - s * B * B
        + (a ** 4) * (
            ((c1 * c1 + c2 * c2) ** 2) * (lam * lam)
            - 2 * ((c1 * c1 - c2 * c2) * c3 + 2 * c1 * c2 * c4 - 2 * (c3 * c3 + c4 * c4) * s) * Q
        )
    )
    return R, w, P, Q


def param_fh_from_sw(
    a: Fraction,
    c1: Fraction,
    c2: Fraction,
    c3: Fraction,
    c4: Fraction,
    lam: Fraction,
    delta: Fraction,
    s: Fraction,
    w: Fraction,
) -> tuple[Fraction, Fraction]:
    u = c1 * c1 - c2 * c2 - 4 * c3 * s
    v = 2 * (c1 * c2 - 2 * c4 * s)
    P = u * u + v * v
    Q = (s + delta) ** 2 + 2 * (s - delta) * (lam ** 2) + (lam ** 4)
    mix = (c1 * c1 - c2 * c2) * u + 2 * c1 * c2 * v
    s2 = 2 * s * s
    f = (
        Q
        + (a * a) * (c1 * c1 + c2 * c2) * ((s + delta) ** 2 - 2 * s * (lam ** 2) - (lam ** 4)) / s2
        + (a ** 4) * (4 * s * P * delta * (lam * lam) - mix * (s + delta + lam * lam) * Q) / (s2 * w)
    )
    h = (
        -s
        - (lam * lam) / 2
        + (a * a) * (c1 * c1 + c2 * c2) * (lam * lam - delta) / (4 * s * s)
        + (a ** 4) * (mix * Q - s * P * (s + delta + lam * lam)) / (4 * s * s * w)
    )
    return f, h


def main() -> int:
    checks: list[dict[str, str]] = []

    # 1. Verify exact polynomial identity -4*s*R(s) == w^2 - a^4*P*Q across generic rational points
    params = [
        (Fraction(1), Fraction(2), Fraction(1), Fraction(1), Fraction(3), Fraction(1), Fraction(2), Fraction(5), Fraction(3), Fraction(2)),
        (Fraction(2), Fraction(3), Fraction(2), Fraction(1), Fraction(1), Fraction(2), Fraction(1), Fraction(-1), Fraction(4), Fraction(3)),
        (Fraction(3), Fraction(1), Fraction(4), Fraction(2), Fraction(-1), Fraction(1), Fraction(3), Fraction(2), Fraction(-2), Fraction(1, 2)),
    ]
    for idx, args in enumerate(params):
        a, c1, c2, c3, c4, lam, delta, f, h, s = args
        R, w, P, Q = eval_R_w_PQ(a, c1, c2, c3, c4, lam, delta, f, h, s)
        assert -4 * s * R == w * w - (a ** 4) * P * Q, (idx, -4 * s * R, w * w - (a ** 4) * P * Q)
        checks.append({"check": f"poly_id_{idx}", "lhs": str(-4 * s * R)})

    # 2. Construct exact points on w^2 = a^4*P*Q (e.g. D1 special case c3=c4=0 => P=(c1^2+c2^2)^2 exact square)
    # and verify Theorem 1 parametrization satisfies w(f,h)=w AND R(s)=0!
    for a, c1, c2, lam, delta, s in [
        (Fraction(1), Fraction(2), Fraction(1), Fraction(1), Fraction(1), Fraction(2)),
        (Fraction(2), Fraction(3), Fraction(4), Fraction(2), Fraction(3), Fraction(1)),
    ]:
        # Force Q square by picking delta = 0 or lam = 0: Q = (s + delta + lam^2)^2 when delta=0 => Q = (s+lam^2)^2
        # Let's pick c3=0, c4=0, delta=0 so PQ is an explicit square: w = a^2*(c1^2+c2^2)*(s+lam^2)
        c3, c4, delta0 = Fraction(0), Fraction(0), Fraction(0)
        w0 = (a * a) * (c1 * c1 + c2 * c2) * (s + lam * lam)
        f0, h0 = param_fh_from_sw(a, c1, c2, c3, c4, lam, delta0, s, w0)
        R_val, w_val, P_val, Q_val = eval_R_w_PQ(a, c1, c2, c3, c4, lam, delta0, f0, h0, s)
        assert w_val == w0
        assert w_val * w_val == (a ** 4) * P_val * Q_val
        assert R_val == 0
        checks.append({"check": f"thmSigma_exact_{a}_{s}", "f": str(f0), "h": str(h0)})

    # 3. Verify Jacobian det([ -2s, -4s*(s+delta+lam^2) ; -2, -4*(2s+delta+lam^2) ]) == 8*s^2
    for s in (Fraction(1), Fraction(3), Fraction(-5, 2)):
        for k in (Fraction(0), Fraction(7), Fraction(11, 3)):
            j11, j12 = -2 * s, -4 * s * (s + k)
            j21, j22 = Fraction(-2), -4 * (2 * s + k)
            det = j11 * j22 - j12 * j21
            assert det == 8 * s * s
    checks.append({"check": "jacobian_8s2", "value": "exact"})

    # 4. Discriminant of Q(s) = s^2 + 2*(delta+lam^2)*s + (delta-lam^2)^2 equals 16*delta*lam^2
    for d in (-3, 0, 2, 5):
        for l in (0, 1, 3):
            b_coeff = 2 * (d + l * l)
            c_coeff = (d - l * l) ** 2
            disc_q = b_coeff * b_coeff - 4 * c_coeff
            assert disc_q == 16 * d * l * l
    checks.append({"check": "disc_Q_16_delta_lam2", "value": "exact"})

    digest = hashlib.sha256(
        json.dumps(checks, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
