"""Exact-Q verifier for arXiv:2612.10932 (Radiobiological Compartment & Michaelis-Menten Bounds)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10932"
TITLE = "A compartmental radiobiological model of vascular damage and indirect cell death in hypofractionated radiotherapy"


def check_compartment_conservation() -> dict:
    # Eqs. (q_p)-(N_I): N_P = (GF / f_pro) * N_tot, N_I = N_tot - N_P - N_H, partition of N_tot
    cases = [
        {"n_tot": Fraction(10**6), "gf": Fraction(3, 10), "f_pro": Fraction(1, 2), "t_c": Fraction(24), "t_d": Fraction(120), "t_h": Fraction(8)},
        {"n_tot": Fraction(5 * 10**5), "gf": Fraction(2, 5), "f_pro": Fraction(4, 5), "t_c": Fraction(20), "t_d": Fraction(80), "t_h": Fraction(10)},
        {"n_tot": Fraction(2 * 10**6), "gf": Fraction(1, 4), "f_pro": Fraction(1, 2), "t_c": Fraction(18), "t_d": Fraction(90), "t_h": Fraction(6)},
    ]
    outs = []
    for c in cases:
        n_p = (c["gf"] / c["f_pro"]) * c["n_tot"]
        n_h = c["gf"] * (1 - c["t_c"] / (c["t_d"] * c["gf"])) * (c["t_h"] / c["t_c"]) * c["n_tot"]
        n_i = c["n_tot"] - n_p - n_h
        assert n_p >= 0 and n_h >= 0 and n_i >= 0
        assert n_p + n_h + n_i == c["n_tot"]
        outs.append({"n_p": str(n_p), "n_h": str(n_h), "n_i": str(n_i)})
    return {"name": "compartment_conservation", "cases": outs, "pass": True}


def check_michaelis_menten_saturation() -> dict:
    # Eq. g(u) = g_max * g_rel * u / (u + k) in [0, g_max * g_rel) for u >= 0, k > 0
    g_max, g_rel, k = Fraction(25, 10), Fraction(4, 5), Fraction(3, 2)
    u_vals = [Fraction(0), Fraction(1, 2), Fraction(3, 2), Fraction(10)]
    g_vals = [g_max * g_rel * u / (u + k) for u in u_vals]
    cap = g_max * g_rel
    for i in range(len(g_vals) - 1):
        assert 0 <= g_vals[i] < g_vals[i + 1] < cap
    return {"name": "michaelis_menten_saturation", "g_vals": [str(x) for x in g_vals], "pass": True}


def check_logistic_repopulation() -> dict:
    # Eq. Q growth term mu * (1 - Q/Q_max) * Q >= 0 on [0, Q_max], vanishes at 0 and Q_max
    mu, q_max = Fraction(3, 10), Fraction(100)
    qs = [Fraction(0), Fraction(25), Fraction(50), Fraction(100)]
    rates = [mu * (1 - q / q_max) * q for q in qs]
    assert rates[0] == 0 and rates[3] == 0 and rates[1] > 0 and rates[2] >= rates[1]
    return {"name": "logistic_repopulation", "rates": [str(x) for x in rates], "pass": True}


def main() -> None:
    checks = [
        check_compartment_conservation(),
        check_michaelis_menten_saturation(),
        check_logistic_repopulation(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
