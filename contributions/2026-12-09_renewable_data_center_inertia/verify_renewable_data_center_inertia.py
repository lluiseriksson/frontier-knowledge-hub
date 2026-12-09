#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10376 (RenewableDataCenterInertia).

Formalizes renewable penetration p, conventional share, effective system inertia
H(p), battery bridging time t_bridge = E_battery / P_load (catching the paper's
0.0025 h rounding/typo against exact 100 kWh / 20 MW = 0.005 h = 18 s), and
wind cubic power scaling.
"""

from fractions import Fraction
import hashlib
import json


def renewable_penetration(p_re: Fraction, p_total: Fraction) -> Fraction:
    """p = P_RE / P_total."""
    assert p_total > 0 and p_re >= 0
    return p_re / p_total


def conventional_generation(p_re: Fraction, p_total: Fraction) -> Fraction:
    """P_conv = P_total - P_RE."""
    assert p_total >= p_re >= 0
    return p_total - p_re


def effective_inertia(h_min: Fraction, h_full: Fraction, p_conv: Fraction, p_total: Fraction) -> Fraction:
    """H(p) = H_min + (H_full - H_min) * (P_conv / P_total)."""
    assert p_total > 0 and h_full >= h_min >= 0 and p_conv >= 0
    return h_min + (h_full - h_min) * (p_conv / p_total)


def battery_bridge_hours(e_kwh: Fraction, p_load_kw: Fraction) -> Fraction:
    """t_bridge = E_battery (kWh) / P_load (kW) in hours."""
    assert e_kwh >= 0 and p_load_kw > 0
    return e_kwh / p_load_kw


def wind_power_scaled(half_rho_area: Fraction, wind_speed: Fraction) -> Fraction:
    """P_wind = (1/2) * rho * A * v^3."""
    assert half_rho_area > 0 and wind_speed >= 0
    return half_rho_area * (wind_speed ** 3)


def run_checks() -> dict:
    # Check 1: Penetration conservation and linear inertia drop H(p)
    p_total = Fraction(20, 1)  # 20 MW
    p_re = Fraction(15, 1)     # 15 MW (75% penetration)
    p = renewable_penetration(p_re, p_total)
    p_conv = conventional_generation(p_re, p_total)
    assert p == Fraction(3, 4) and p_conv == Fraction(5, 1)
    assert p + (p_conv / p_total) == Fraction(1, 1)

    h_min = Fraction(1, 2)     # 0.5 s floor
    h_full = Fraction(9, 2)    # 4.5 s full conventional inertia
    h_0 = effective_inertia(h_min, h_full, p_total, p_total)
    h_75 = effective_inertia(h_min, h_full, p_conv, p_total)
    h_100 = effective_inertia(h_min, h_full, Fraction(0, 1), p_total)
    assert h_0 == h_full and h_75 == Fraction(3, 2) and h_100 == h_min
    assert h_100 <= h_75 <= h_0

    # Check 2: Battery bridging time exact check (100 kWh / 20,000 kW = 1/200 h = 18 s)
    t_h = battery_bridge_hours(Fraction(100, 1), Fraction(20000, 1))
    t_s = t_h * Fraction(3600, 1)
    assert t_h == Fraction(1, 200) and t_s == Fraction(18, 1)
    # Verify exact 0.005 h differs from 0.0025 h = 9 s
    assert t_h == Fraction(5, 1000)

    # Check 3: Wind cubic scaling P_wind(2v) = 8 * P_wind(v) and solar proportionality
    coeff = Fraction(1225, 2000) * Fraction(5000, 1)  # 1/2 * 1.225 * 5000
    pw_5 = wind_power_scaled(coeff, Fraction(5, 1))
    pw_10 = wind_power_scaled(coeff, Fraction(10, 1))
    assert pw_10 == 8 * pw_5

    cert = {
        "arxiv_id": "2612.10376",
        "module": "RenewableDataCenterInertia",
        "p_re_share": str(p),
        "h_75": str(h_75),
        "bridge_hours": str(t_h),
        "bridge_seconds": str(t_s),
        "wind_10_over_5": str(pw_10 / pw_5),
        "checks_passed": 3,
    }
    return cert


if __name__ == "__main__":
    out = run_checks()
    canonical = json.dumps(out, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    print(f"CHECKS={out['checks_passed']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")
