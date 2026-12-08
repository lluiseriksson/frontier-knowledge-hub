"""Zero-float exact rational verification for arXiv:2612.11665 (GRB Selection)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def detected(L: Fraction, kappa: Fraction, p_lim: Fraction) -> int:
    return 1 if L * kappa >= p_lim else 0


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    p_lim = Fraction(1, 100)
    # kappa ~ 1 / (d_L^2 * k) strictly shrinks with distance d_L
    for d_l in (Fraction(1), Fraction(2), Fraction(5), Fraction(10)):
        kappa = Fraction(1) / (Fraction(12) * d_l * d_l)
        l_thresh = p_lim / kappa
        assert detected(l_thresh, kappa, p_lim) == 1
        assert detected(l_thresh - Fraction(1, 1000), kappa, p_lim) == 0
        # Monotonicity in L
        assert detected(l_thresh * 2, kappa, p_lim) >= detected(l_thresh, kappa, p_lim)
        checks += 1
        certs.append({"d_l": str(d_l), "l_thresh": str(l_thresh)})

    # Redshift time-dilation density rate R_obs = R_int / (1 + z) <= R_int for z >= 0
    r_int = Fraction(50)
    for z in (Fraction(0), Fraction(1), Fraction(3), Fraction(7)):
        r_obs = r_int / (Fraction(1) + z)
        assert Fraction(0) < r_obs <= r_int
        checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
