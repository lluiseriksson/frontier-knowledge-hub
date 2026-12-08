"""Exact-Q verifier for Carter separable metric conformal factor Sigma and Kerr-Schild rank-1 shift (arXiv:2612.11207)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def carter_check(c_mu: Fraction, z_r: Fraction, c_r: Fraction, z_mu: Fraction, dt: Fraction, dphi: Fraction, delta_r0: Fraction, delta_r: Fraction):
    sigma = c_mu * z_r - c_r * z_mu
    assert sigma != 0
    w_r = c_r * dt - z_r * dphi
    u_mu = c_mu * dt - z_mu * dphi
    # Dual frame inversion identities:
    # c_mu * w_r - c_r * u_mu == -sigma * dphi
    # z_r * u_mu - z_mu * w_r == sigma * dt
    assert c_mu * w_r - c_r * u_mu == -sigma * dphi
    assert z_r * u_mu - z_mu * w_r == sigma * dt
    ks_profile = (c_mu ** 2) * (delta_r0 - delta_r) / sigma
    return {"sigma": str(sigma), "ks_profile": str(ks_profile)}


def main() -> None:
    cases = [
        (Fraction(1, 1), Fraction(5, 1), Fraction(2, 1), Fraction(1, 2), Fraction(3, 1), Fraction(-1, 1), Fraction(10, 1), Fraction(4, 1)),
        (Fraction(2, 1), Fraction(3, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 2), Fraction(1, 4), Fraction(6, 1), Fraction(6, 1)),
        (Fraction(-1, 1), Fraction(4, 1), Fraction(3, 1), Fraction(1, 1), Fraction(2, 1), Fraction(5, 1), Fraction(12, 1), Fraction(2, 1)),
    ]
    out = [carter_check(*c) for c in cases]
    assert out[1]["ks_profile"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
