"""Zero-float exact rational verification for arXiv:2612.11717 (PointSplatV2 4D Gaussians)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mu_t_func(mu0: tuple[Fraction, Fraction, Fraction], vel: tuple[Fraction, Fraction, Fraction], mu_t: Fraction, t: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    dt = t - mu_t
    return tuple(mu0[i] + vel[i] * dt for i in range(3))  # type: ignore[return-value]


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    mu0 = (Fraction(1, 2), Fraction(-3, 4), Fraction(2))
    vel = (Fraction(2, 5), Fraction(-1, 5), Fraction(3, 10))
    mu_t = Fraction(3, 2)

    assert mu_t_func(mu0, vel, mu_t, mu_t) == mu0
    checks += 1

    # Symmetric midpoint and constant slope ratio
    for delta in (Fraction(1, 4), Fraction(1, 2), Fraction(1)):
        p_hi = mu_t_func(mu0, vel, mu_t, mu_t + delta)
        p_lo = mu_t_func(mu0, vel, mu_t, mu_t - delta)
        mid = tuple((p_hi[i] + p_lo[i]) / 2 for i in range(3))
        slope = tuple((p_hi[i] - p_lo[i]) / (2 * delta) for i in range(3))
        assert mid == mu0 and slope == vel
        checks += 2

    # Temporal opacity decay upper rational envelope (1 + (t-mu_t)^2 / (2*sigma^2))^-1 in (0, 1]
    alpha = Fraction(4, 5)
    sigma_t = Fraction(1, 2)
    for t_num in range(0, 7):
        t = Fraction(t_num, 2)
        u = ((t - mu_t) ** 2) / (2 * sigma_t * sigma_t)
        assert u >= 0
        env = alpha / (1 + u)
        assert 0 < env <= alpha
        checks += 1

    certs.append({"mu_hi_x": str(p_hi[0]), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
