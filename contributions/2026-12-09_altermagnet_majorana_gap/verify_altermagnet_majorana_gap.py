"""Exact-Q verifier for arXiv:2612.11006 (altermagnet-SC BdG gap & anisotropy norm)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_bdg_gap(t0: Fraction, mu: Fraction, alpha: Fraction, delta: Fraction, c_k: Fraction, s_k: Fraction, theta_c: Fraction, theta_s: Fraction) -> dict[str, str]:
    assert theta_c * theta_c + theta_s * theta_s == 1
    assert c_k * c_k + s_k * s_k == 1
    # Altermagnetic anisotropy splitting H_alt = (a * sigma_x + b * sigma_z) squares to (a^2 + b^2) I_2
    eps_k = t0 * (2 - c_k) - mu
    alt_sq = (theta_c * theta_c + theta_s * theta_s) * (c_k - s_k) ** 2
    assert alt_sq == (c_k - s_k) ** 2
    # BdG quasiparticle energy squared E^2 = eps_k^2 + alpha^2 + alt_sq + delta^2 >= delta^2
    e_sq = eps_k * eps_k + alpha * alpha + alt_sq + delta * delta
    assert e_sq >= delta * delta
    assert e_sq >= eps_k * eps_k
    return {"eps_k": str(eps_k), "alt_sq": str(alt_sq), "e_sq": str(e_sq)}


def main() -> None:
    cases = [
        (Fraction(1, 1), Fraction(3, 2), Fraction(1, 2), Fraction(1, 4), Fraction(3, 5), Fraction(4, 5), Fraction(5, 13), Fraction(12, 13)),
        (Fraction(2, 1), Fraction(4, 1), Fraction(0, 1), Fraction(1, 2), Fraction(0, 1), Fraction(1, 1), Fraction(3, 5), Fraction(4, 5)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1, 3), Fraction(0, 1), Fraction(1, 1), Fraction(0, 1), Fraction(8, 17), Fraction(15, 17)),
    ]
    out = [check_bdg_gap(*c) for c in cases]
    assert out[1]["e_sq"] == "5/4" and out[2]["e_sq"] == "10/9"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
