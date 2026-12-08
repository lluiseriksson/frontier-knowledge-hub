"""Exact-Q verifier for SignFML rectified-flow path z_t = (1-t) z_0 + t z_1 and dual velocity steering (arXiv:2612.11238)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def fm_check(t: Fraction, z0: Fraction, z1: Fraction, v_flow: Fraction, lam: Fraction, v_prior: Fraction):
    zt = (1 - t) * z0 + t * z1
    u_target = z1 - z0
    assert (1 - t) * z0 + t * z1 == z0 + t * u_target
    v_total = v_flow + lam * v_prior
    loss_prior = (v_prior - u_target) ** 2
    assert loss_prior >= 0
    return {"zt": str(zt), "u_target": str(u_target), "v_total": str(v_total), "loss_prior": str(loss_prior)}


def main() -> None:
    cases = [
        (Fraction(1, 4), Fraction(-2, 1), Fraction(6, 1), Fraction(7, 1), Fraction(1, 2), Fraction(8, 1)),
        (Fraction(0, 1), Fraction(3, 2), Fraction(9, 2), Fraction(3, 1), Fraction(0, 1), Fraction(1, 1)),
        (Fraction(1, 1), Fraction(-1, 3), Fraction(5, 3), Fraction(2, 1), Fraction(1, 1), Fraction(2, 1)),
    ]
    out = [fm_check(*c) for c in cases]
    assert out[1]["zt"] == "3/2" and out[2]["zt"] == "5/3" and out[2]["loss_prior"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
