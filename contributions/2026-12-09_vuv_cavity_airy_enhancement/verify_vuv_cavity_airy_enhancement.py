"""Exact-Q verifier for arXiv:2612.10887 (229Th VUV Cavity Airy & Enhancement Bounds)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10887"
TITLE = "A high-power solid-state continuous-wave vacuum ultraviolet laser for 229Th nuclear clocks"


def check_airy_transmission_enclosure() -> dict:
    # Eqs. (eqn_app1:intracavity_power)-(eqn_app1:finesse): P_ic / (A * P_in) = 1 / (1 + coeff * sin^2(d/2)) in (0, 1]
    finesse_vals = [Fraction(20), Fraction(100), Fraction(500)]
    pi_up = Fraction(355, 113)
    sin_sq_vals = [Fraction(0), Fraction(1, 16), Fraction(1, 2), Fraction(1)]
    outs = []
    for f_cav in finesse_vals:
        coeff = 4 * (f_cav**2) / (pi_up**2)
        for s2 in sin_sq_vals:
            airy = Fraction(1) / (1 + coeff * s2)
            assert 0 < airy <= 1
            if s2 == 0:
                assert airy == 1
            outs.append(str(airy))
    return {"name": "airy_transmission_enclosure", "sample": outs[:4], "pass": True}


def check_enhancement_lossless_cap() -> dict:
    # Eq. (eqn_app1:enhancement_factor): A(R, T_c) = (1 - R) / (1 - x)^2 with x = sqrt(R * T_c)
    # Using exact square rational roots r_sq = x_r^2, t_sq = x_t^2
    cases = [
        {"xr": Fraction(99, 100), "xt": Fraction(98, 100)},
        {"xr": Fraction(95, 100), "xt": Fraction(1)},
        {"xr": Fraction(90, 100), "xt": Fraction(95, 100)},
    ]
    enh = []
    for c in cases:
        r = c["xr"] ** 2
        x = c["xr"] * c["xt"]
        a_enh = (1 - r) / ((1 - x) ** 2)
        a_lossless = (1 + c["xr"]) / (1 - c["xr"])  # (1 - xr^2)/(1 - xr)^2
        assert a_enh <= a_lossless
        if c["xt"] == 1:
            assert a_enh == a_lossless
        enh.append(str(a_enh))
    return {"name": "enhancement_lossless_cap", "enhancements": enh, "pass": True}


def check_finesse_monotonicity() -> dict:
    # Eq. (eqn_app1:finesse): F = pi * (RT_c)^(1/4) / (1 - (RT_c)^(1/2)) strictly increases as root u in (0, 1) increases
    pi_rat = Fraction(355, 113)
    us = [Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)]  # u = (R*T_c)^(1/4)
    fs = [pi_rat * u / (1 - u * u) for u in us]
    for i in range(len(fs) - 1):
        assert 0 < fs[i] < fs[i + 1]
    return {"name": "finesse_monotonicity", "finesses": [str(x) for x in fs], "pass": True}


def main() -> None:
    checks = [
        check_airy_transmission_enclosure(),
        check_enhancement_lossless_cap(),
        check_finesse_monotonicity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
