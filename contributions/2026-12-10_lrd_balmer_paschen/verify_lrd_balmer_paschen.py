"""Exact zero-float verifier for arXiv:2612.08796 (Balmer Degeneracies & Paschen Diagnostics)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Algebraic Poisson R_2(T) = 2*p0(0)*p0(2) / p0(1)^2 == 1 identically (eq:R2_def)
    for t_val in (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(4)):
        q0 = Fraction(1)
        q1 = t_val
        q2 = (t_val * t_val) / Fraction(2)
        r2_poisson = (Fraction(2) * q0 * q2) / (q1 * q1)
        assert r2_poisson == Fraction(1)
    checks_passed += 1

    # Check 2: Mixture convexity / Cauchy-Schwarz R_2 > 1 under inhomogeneous cloud tau_i (eq:R2_def)
    w1, w2 = Fraction(1, 3), Fraction(2, 3)
    t1, t2 = Fraction(1), Fraction(4)
    s0 = w1 + w2
    s1 = w1 * t1 + w2 * t2
    s2 = w1 * t1 * t1 + w2 * t2 * t2
    r2_mix = (s0 * s2) / (s1 * s1)
    cs_gap = s0 * s2 - s1 * s1
    assert cs_gap == w1 * w2 * ((t1 - t2) ** 2) == Fraction(2) > Fraction(0)
    assert r2_mix == Fraction(11, 9) > Fraction(1)
    checks_passed += 1

    # Check 3: Exponentially reweighted escape fraction monotonicity w_l(N; T, eps) = (1+eps)^{-N} p_0 (eq:girsanov_weights, eq:fesc_sum)
    eps_a, eps_b = Fraction(1, 4), Fraction(1, 2)
    p_weights = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    f_a = sum((Fraction(1) / (Fraction(1) + eps_a)) ** n * p_weights[n] for n in range(3))
    f_b = sum((Fraction(1) / (Fraction(1) + eps_b)) ** n * p_weights[n] for n in range(3))
    assert f_b < f_a < Fraction(1)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08796",
        "checks": checks_passed,
        "r2_mix": str(r2_mix),
        "cs_gap": str(cs_gap),
        "f_a": str(f_a),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
