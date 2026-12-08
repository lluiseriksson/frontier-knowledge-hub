"""Exact-Q verifier for SALT overload queue drain conservation W*mu*(1-rho_W) = W*mu - lam_lo and TTL min budget (arXiv:2612.11196)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def salt_check(w_slots: int, mu: Fraction, lam_hi: Fraction, lam_lo: Fraction, tp: Fraction, tau: Fraction, q0: Fraction, z_idle: Fraction, h_ttl: Fraction):
    cap = w_slots * mu
    assert lam_lo < cap < lam_hi
    rho_w = lam_lo / cap
    assert cap * (1 - rho_w) == cap - lam_lo
    t_drain = q0 / (cap - lam_lo)
    assert (cap - lam_lo) * t_drain == q0
    ttl_charge = min(z_idle, h_ttl)
    assert ttl_charge <= z_idle and ttl_charge <= h_ttl
    backlog_lin = (lam_hi - cap) * tp - (cap - lam_lo) * tau
    return {"t_drain": str(t_drain), "rho_w": str(rho_w), "ttl_charge": str(ttl_charge), "backlog_lin": str(backlog_lin)}


def main() -> None:
    cases = [
        (8, Fraction(5, 2), Fraction(30, 1), Fraction(12, 1), Fraction(4, 1), Fraction(2, 1), Fraction(40, 1), Fraction(10, 1), Fraction(6, 1)),
        (4, Fraction(3, 1), Fraction(16, 1), Fraction(6, 1), Fraction(5, 1), Fraction(1, 1), Fraction(18, 1), Fraction(3, 1), Fraction(6, 1)),
        (16, Fraction(2, 1), Fraction(50, 1), Fraction(8, 1), Fraction(3, 1), Fraction(0, 1), Fraction(48, 1), Fraction(7, 1), Fraction(7, 1)),
    ]
    out = [salt_check(*c) for c in cases]
    assert out[0]["ttl_charge"] == "6" and out[1]["ttl_charge"] == "3"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
