"""Exact-Q verifier for ionized stellar EOS 1/mu = 2X + (3/4)Y + (1/2)Z = 2 - (5/4)Y - (3/2)Z under X+Y+Z=1 (arXiv:2612.11142)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def stellar_mu_check(y_he: Fraction, z_met: Fraction, zeta_star: Fraction, zeta_lobe: Fraction):
    x_h = 1 - y_he - z_met
    assert x_h >= 0 and y_he >= 0 and z_met >= 0
    inv_mu = 2 * x_h + Fraction(3, 4) * y_he + Fraction(1, 2) * z_met
    inv_mu_alt = 2 - Fraction(5, 4) * y_he - Fraction(3, 2) * z_met
    assert inv_mu == inv_mu_alt and inv_mu > 0
    mu = Fraction(1, 1) / inv_mu
    assert Fraction(1, 2) <= mu <= 2
    r_roche_rate = zeta_star - zeta_lobe
    return {"x_h": str(x_h), "mu": str(mu), "dlnR_rl": str(r_roche_rate)}


def main() -> None:
    cases = [
        (Fraction(7, 25), Fraction(1, 50), Fraction(2, 1), Fraction(1, 2)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(-1, 3), Fraction(1, 2)),
        (Fraction(0, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)),
    ]
    out = [stellar_mu_check(*c) for c in cases]
    assert out[1]["mu"] == "4/3" and out[2]["mu"] == "2" and out[2]["dlnR_rl"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
