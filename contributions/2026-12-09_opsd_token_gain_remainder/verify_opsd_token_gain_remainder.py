"""Exact-Q verifier for arXiv:2612.10933 (Meta-Learning Token OPSD Gain Remainder)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10933"
TITLE = "Meta-Learning for Token-level Visual Evidence Selection in On-Policy Self-Distillation"


def check_gain_decomposition_and_remainder() -> dict:
    # Eqs. (eq:theory-paired-gain), (eq:theory-gain-decomposition), (eq:theory-gain-remainder)
    cases = [
        {"r_th": Fraction(1, 2), "r_on": Fraction(7, 10), "r_off": Fraction(11, 20), "g": Fraction(3, 2), "d_on": Fraction(1, 5), "d_off": Fraction(1, 10), "L_R": Fraction(4)},
        {"r_th": Fraction(2, 5), "r_on": Fraction(13, 20), "r_off": Fraction(9, 20), "g": Fraction(5, 4), "d_on": Fraction(1, 4), "d_off": Fraction(1, 12), "L_R": Fraction(6)},
        {"r_th": Fraction(3, 5), "r_on": Fraction(3, 5), "r_off": Fraction(3, 5), "g": Fraction(1), "d_on": Fraction(0), "d_off": Fraction(0), "L_R": Fraction(3)},
    ]
    outs = []
    for c in cases:
        delta = c["r_on"] - c["r_off"]
        assert c["r_on"] - c["r_th"] == delta + (c["r_off"] - c["r_th"])
        lin = c["g"] * (c["d_on"] - c["d_off"])
        eps = delta - lin
        bound = (c["L_R"] / 2) * (c["d_on"] ** 2 + c["d_off"] ** 2)
        assert abs(eps) <= bound
        outs.append({"delta": str(delta), "eps": str(eps), "bound": str(bound)})
    return {"name": "gain_decomposition_and_remainder", "cases": outs, "pass": True}


def check_step_norm_monotonicity() -> dict:
    # Bound increases monotonically with L_R >= 0 and step norms ||d_on||, ||d_off||
    d_on, d_off = Fraction(1, 5), Fraction(1, 10)
    l_vals = [Fraction(1), Fraction(2), Fraction(4), Fraction(8)]
    b_vals = [(l / 2) * (d_on**2 + d_off**2) for l in l_vals]
    for i in range(len(b_vals) - 1):
        assert 0 <= b_vals[i] <= b_vals[i + 1]
    return {"name": "step_norm_monotonicity", "bounds": [str(x) for x in b_vals], "pass": True}


def check_symmetric_step_cross_bound() -> dict:
    # 2 * |d_on * d_off| <= d_on^2 + d_off^2
    pairs = [(Fraction(1, 5), Fraction(1, 10)), (Fraction(-1, 3), Fraction(1, 4)), (Fraction(3, 7), Fraction(3, 7))]
    for a, b in pairs:
        assert 2 * abs(a * b) <= a * a + b * b
        assert (a - b) ** 2 == a * a + b * b - 2 * a * b >= 0
    return {"name": "symmetric_step_cross_bound", "pairs": len(pairs), "pass": True}


def main() -> None:
    checks = [
        check_gain_decomposition_and_remainder(),
        check_step_norm_monotonicity(),
        check_symmetric_step_cross_bound(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
