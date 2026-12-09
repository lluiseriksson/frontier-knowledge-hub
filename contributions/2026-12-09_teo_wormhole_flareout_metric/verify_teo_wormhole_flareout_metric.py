"""Exact-Q verifier for arXiv:2612.10916 (Rotating Teo Wormhole Metric & Flare-Out)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10916"
TITLE = "Testing the viability of Rotating Teo Wormholes as a Source of Astrophysical Flares under-various Multi-Source Observations"


def check_papapetrou_determinant() -> dict:
    # Eqs. (eqn:tphi-submatrix), (eqn:D2): det G = g_tt * g_pp - g_tp^2 = -D^2 <= 0
    cases = [
        {"n": Fraction(9, 10), "k": Fraction(11, 10), "r": Fraction(3), "sin_th": Fraction(1), "w": Fraction(1, 5)},
        {"n": Fraction(4, 5), "k": Fraction(6, 5), "r": Fraction(5, 2), "sin_th": Fraction(3, 5), "w": Fraction(2, 7)},
    ]
    outs = []
    for c in cases:
        g_pp = (c["k"] * c["r"] * c["sin_th"]) ** 2
        g_tp = -c["w"] * g_pp
        g_tt = -(c["n"] ** 2) + (c["w"] ** 2) * g_pp
        det_g = g_tt * g_pp - g_tp * g_tp
        d2 = (c["n"] * c["k"] * c["r"] * c["sin_th"]) ** 2
        assert det_g == -d2 <= 0
        assert g_tp * g_tp - g_tt * g_pp == d2 >= 0
        outs.append({"det_g": str(det_g), "neg_d2": str(-d2)})
    return {"name": "papapetrou_determinant", "cases": outs, "pass": True}


def check_throat_flareout_condition() -> dict:
    # Eqs. (eqn:shape), (eqn:flareout): at r = b, (b - b_r * b)/(2*b^2) = (1 - b_r)/(2*b) > 0 iff b_r < 1 (for b > 0)
    trials = [
        {"b": Fraction(2), "b_r": Fraction(-1)},
        {"b": Fraction(3, 2), "b_r": Fraction(0)},
        {"b": Fraction(5), "b_r": Fraction(1, 2)},
    ]
    vals = []
    for t in trials:
        flare = (t["b"] - t["b_r"] * t["b"]) / (2 * t["b"] ** 2)
        assert flare == (1 - t["b_r"]) / (2 * t["b"]) > 0
        vals.append(str(flare))
    return {"name": "throat_flareout_condition", "flare_vals": vals, "pass": True}


def check_ergoregion_crossing_bound() -> dict:
    # g_tt = -N^2 + w^2 g_pp changes sign at |w| = N / sqrt(g_pp); ratio w^2 g_pp / N^2 < 1 outside ergosphere
    n, g_pp = Fraction(4, 5), Fraction(9)
    ws = [Fraction(0), Fraction(1, 5), Fraction(4, 15)]
    for w in ws:
        g_tt = -(n * n) + (w * w) * g_pp
        if abs(w) < n / 3:
            assert g_tt < 0
        else:
            assert g_tt == 0
    return {"name": "ergoregion_crossing_bound", "pass": True}


def main() -> None:
    checks = [
        check_papapetrou_determinant(),
        check_throat_flareout_condition(),
        check_ergoregion_crossing_bound(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
