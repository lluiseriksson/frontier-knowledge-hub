"""Exact-Q verifier for arXiv:2612.11025 (SPARE paired shared-control risk & penalty)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_spare_risk(
    u: Fraction,
    delta: Fraction,
    eps: Fraction,
    rho_a: Fraction,
    rho_u: Fraction,
    rho_prox: Fraction,
    rho_vel: Fraction,
    w_rel: Fraction,
    w_abs: Fraction,
) -> dict[str, str]:
    assert Fraction(0, 1) < eps < Fraction(1, 2)
    assert 0 <= rho_a and 0 <= rho_u and 0 <= rho_prox and 0 <= rho_vel
    assert w_rel >= 0 and w_abs >= 0
    m = max(eps, min(1 - eps, u + delta))
    assert eps <= m <= 1 - eps
    dev_sq = (m - u) * (m - u)
    assert dev_sq >= 0
    rho_delay = max(rho_prox, rho_vel)
    rho_full = max(rho_a, rho_delay)
    assert rho_full >= rho_a and rho_full >= rho_prox and rho_full >= rho_vel
    rel_pen = max(Fraction(0, 1), rho_a - rho_u)
    opp_pen = max(Fraction(0, 1), rho_u - rho_a)
    assert rel_pen - opp_pen == rho_a - rho_u
    assert rel_pen + opp_pen == abs(rho_a - rho_u)
    total_pen = w_rel * rel_pen + w_abs * rho_full
    if rho_a <= rho_u:
        assert rel_pen == 0 and total_pen == w_abs * rho_full
    return {"m": str(m), "rho_full": str(rho_full), "total_pen": str(total_pen)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 4), Fraction(1, 10), Fraction(3, 4), Fraction(1, 2), Fraction(1, 4), Fraction(2, 5), Fraction(2, 1), Fraction(1, 1)),
        (Fraction(2, 5), Fraction(-1, 2), Fraction(1, 5), Fraction(1, 3), Fraction(2, 3), Fraction(1, 2), Fraction(1, 4), Fraction(3, 1), Fraction(1, 2)),
        (Fraction(9, 10), Fraction(1, 2), Fraction(1, 8), Fraction(4, 5), Fraction(4, 5), Fraction(9, 10), Fraction(3, 5), Fraction(1, 1), Fraction(2, 1)),
    ]
    out = [check_spare_risk(*c) for c in cases]
    assert out[0]["total_pen"] == "5/4" and out[1]["m"] == "1/5" and out[2]["m"] == "7/8"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
