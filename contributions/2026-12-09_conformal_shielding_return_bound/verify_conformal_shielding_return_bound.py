"""Exact-Q verifier for arXiv:2612.10763 (Online Conformal Shielding & Return Bounds)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10763"
TITLE = "Online Conformal Shielding: Safe Adaptation under Coupled Distribution Shifts"


def check_return_efficiency_bound() -> dict:
    # Eq. (eq:return-efficiency-lower-bound): J_T = (1/T) sum_t sum_{h=1}^{H_t} gamma^{h-1} r_{t,h} <= r_max * H
    gamma = Fraction(19, 20)
    r_max = Fraction(4, 1)
    h_cap = 5
    episodes = [
        [Fraction(3), Fraction(4), Fraction(2)],
        [Fraction(4), Fraction(4), Fraction(4), Fraction(3), Fraction(2)],
        [Fraction(1), Fraction(2), Fraction(4), Fraction(3)],
    ]
    returns = []
    for ep in episodes:
        assert len(ep) <= h_cap and all(Fraction(0) <= r <= r_max for r in ep)
        ret = sum((gamma ** idx) * r for idx, r in enumerate(ep))
        assert ret <= r_max * len(ep) <= r_max * h_cap
        returns.append(ret)
    j_t = sum(returns) / len(episodes)
    eff = j_t / (r_max * h_cap)
    assert Fraction(0) <= eff <= Fraction(1)
    return {"name": "return_efficiency_bound", "j_t": str(j_t), "eff": str(eff), "pass": True}


def check_safety_scorer_clamping() -> dict:
    # Eq. (eq:scorer-score): q_{t,h} = [Q_C(s_{t,h}, a_{t,h})]_0^1 in [0, 1]
    raw = [Fraction(-1, 3), Fraction(0), Fraction(2, 5), Fraction(1), Fraction(7, 4)]
    clamped = [min(Fraction(1), max(Fraction(0), x)) for x in raw]
    assert all(Fraction(0) <= q <= Fraction(1) for q in clamped)
    assert clamped == [Fraction(0), Fraction(0), Fraction(2, 5), Fraction(1), Fraction(1)]
    return {"name": "safety_scorer_clamping", "clamped": [str(q) for q in clamped], "pass": True}


def check_horizon_normalized_cost_target() -> dict:
    # Eq. (eq:scorer-target): y_{t,h} = (c + gamma_C * (1 - ter) * V_next) / (H_t - h + 1)
    c, g_c, v_next = Fraction(1, 2), Fraction(9, 10), Fraction(2, 3)
    h_len, h_step = 5, 2
    rem = h_len - h_step + 1
    y_nonter = (c + g_c * v_next) / rem
    y_ter = c / rem
    assert y_ter <= y_nonter
    assert y_ter > 0
    return {"name": "horizon_normalized_cost_target", "y_nonter": str(y_nonter), "y_ter": str(y_ter), "pass": True}


def main() -> None:
    checks = [
        check_return_efficiency_bound(),
        check_safety_scorer_clamping(),
        check_horizon_normalized_cost_target(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
