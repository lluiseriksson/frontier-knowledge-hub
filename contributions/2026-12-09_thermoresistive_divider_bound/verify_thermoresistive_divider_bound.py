"""Exact-Q verifier for arXiv:2612.10901 (Balanced Photothermal IR Membrane Divider)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10901"
TITLE = "Balanced photothermal infrared spectroscopy with thermoresistive silicon nitride membranes"


def check_thermal_divider_attenuation() -> dict:
    # Eq. (eq:dTel): dT_el = P_a * (R_loss * R_frame) / (R_loss + R_perf + R_frame)
    cases = [
        {"pa": Fraction(1, 50), "rl": Fraction(12000), "rp": Fraction(3000), "rf": Fraction(8000)},
        {"pa": Fraction(1, 40), "rl": Fraction(15000), "rp": Fraction(0), "rf": Fraction(10000)},
    ]
    outs = []
    for c in cases:
        den = c["rl"] + c["rp"] + c["rf"]
        dt_el = c["pa"] * (c["rl"] * c["rf"]) / den
        assert 0 < dt_el <= c["pa"] * c["rl"]
        assert dt_el <= c["pa"] * c["rf"]
        outs.append(str(dt_el))
    # Perforated resistance rp > 0 reduces dT_el vs rp = 0
    dt_with_rp = cases[0]["pa"] * (cases[0]["rl"] * cases[0]["rf"]) / (cases[0]["rl"] + cases[0]["rp"] + cases[0]["rf"])
    dt_no_rp = cases[0]["pa"] * (cases[0]["rl"] * cases[0]["rf"]) / (cases[0]["rl"] + cases[0]["rf"])
    assert dt_with_rp < dt_no_rp
    return {"name": "thermal_divider_attenuation", "dt_els": outs, "pass": True}


def check_wheatstone_bridge_linearity() -> dict:
    # Eq. (eq:bridge): V_b = (V_d / 2) * (dR / R0)
    vd, r0 = Fraction(5), Fraction(2500)
    drs = [Fraction(-10), Fraction(0), Fraction(10), Fraction(25)]
    vbs = [(vd / 2) * (dr / r0) for dr in drs]
    assert vbs[1] == 0 and vbs[0] + vbs[2] == 0 and vbs[3] > vbs[2]
    return {"name": "wheatstone_bridge_linearity", "vbs": [str(x) for x in vbs], "pass": True}


def check_radiation_linearization_gap() -> dict:
    # Eq. (eq:theta_rad): (T0 + dT)^4 - T0^4 >= 4 * T0^3 * dT for T0 >= 0, dT >= 0
    t0 = Fraction(300)
    dts = [Fraction(0), Fraction(1), Fraction(5), Fraction(20)]
    for dt in dts:
        exact = (t0 + dt) ** 4 - t0**4
        lin = 4 * (t0**3) * dt
        assert exact >= lin >= 0
    return {"name": "radiation_linearization_gap", "dts": [str(x) for x in dts], "pass": True}


def main() -> None:
    checks = [
        check_thermal_divider_attenuation(),
        check_wheatstone_bridge_linearity(),
        check_radiation_linearization_gap(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
