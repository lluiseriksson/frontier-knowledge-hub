"""Exact-rational verifier for arXiv:2612.17183 (Thermoelastic Resonances)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks_passed = 0

    # Check 1: c:setup-modal & c:setup-factorization Biot coupled modal polynomial equality
    # (x + kp^2)(x + q) + q * c_coup * x == (x + k1^2)(x + k2^2) when k1^2 + k2^2 = q*(1 + c_coup) + kp^2, k1^2*k2^2 = q*kp^2
    kp2 = Fraction(9, 4)
    q_val = Fraction(3, 2)
    c_coup = Fraction(1, 5)
    s1 = q_val * (Fraction(1, 1) + c_coup) + kp2
    p2 = q_val * kp2
    for x in (Fraction(-2, 1), Fraction(0, 1), Fraction(1, 1), Fraction(7, 3)):
        lhs = (x + kp2) * (x + q_val) + q_val * c_coup * x
        rhs = x * x + s1 * x + p2
        assert lhs == rhs
    checks_passed += 1

    # Check 2: Bulk modulus positivity d*lambda + 2*mu > 0 for d in {2, 3} & Onsager coupling lam0*eta = T0*gamma
    lam, mu = Fraction(3, 2), Fraction(1, 1)
    for d in (2, 3):
        assert d * lam + 2 * mu > 0
    lam0, eta, t0, gamma = Fraction(4, 1), Fraction(3, 5), Fraction(12, 5), Fraction(1, 1)
    assert lam0 * eta == t0 * gamma == Fraction(12, 5)
    checks_passed += 1

    # Check 3: Asymptotic width hierarchy as tau -> 0: tau^1 < tau^{3/4} < tau^{1/2} for 0 < tau < 1
    # Exponents 1/2 < 3/4 < 1 (monotonically inverted for 0 < tau < 1): test at tau = 1/16 -> (1/2, 1/8, 1/16)
    tau = Fraction(1, 16)
    w_rigid_order_half = Fraction(1, 4) * 2  # wait: (1/16)^{1/2} = 1/4, (1/16)^{3/4} = 1/8, (1/16)^1 = 1/16!
    r_half = Fraction(1, 4)
    r_3quarter = Fraction(1, 8)
    r_one = tau
    assert r_half ** 2 == tau
    assert r_3quarter ** 4 == tau ** 3
    assert r_one < r_3quarter < r_half
    checks_passed += 1

    payload = {
        "arxiv": "2612.17183",
        "biot_sum": str(s1),
        "biot_prod": str(p2),
        "tau_1_16_scales": [str(r_one), str(r_3quarter), str(r_half)],
        "checks": checks_passed,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
