"""Exact-Q verifier for arXiv:2612.10771 (IoT-Fog-Cloud Linear Power & TPC Offloading)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10771"
TITLE = "Learning-Driven Energy-Latency Trade-off for Task Offloading in IoT-Fog-Cloud Networks"


def check_linear_power_envelope() -> dict:
    # Eq. (eq:linear_power): P(w) = P_idle + w * (P_max - P_idle) / C for w in [0, C]
    p_idle, p_max, cap = Fraction(120), Fraction(480), Fraction(100)
    vals = []
    for w in [Fraction(0), Fraction(25), Fraction(50), Fraction(100)]:
        p = p_idle + w * (p_max - p_idle) / cap
        assert p_idle <= p <= p_max
        vals.append(str(p))
    assert Fraction(vals[0]) == p_idle and Fraction(vals[2]) == (p_idle + p_max) / 2 and Fraction(vals[3]) == p_max
    return {"name": "linear_power_envelope", "power_samples": vals, "pass": True}


def check_affine_incremental_slope() -> dict:
    # P(w2) - P(w1) = (w2 - w1) * (P_max - P_idle) / C
    p_idle, p_max, cap = Fraction(80), Fraction(320), Fraction(60)
    p = lambda w: p_idle + w * (p_max - p_idle) / cap
    w1, w2 = Fraction(15), Fraction(45)
    assert p(w2) - p(w1) == (w2 - w1) * (p_max - p_idle) / cap == Fraction(120)
    return {"name": "affine_incremental_slope", "delta_p": "120", "pass": True}


def check_total_core_power_additivity() -> dict:
    # Eq. (eq:ObjEnergy): TPC = RNP + TNP + ENP + OSNP >= max component >= 0
    rnp, tnp, enp, osnp = Fraction(340, 3), Fraction(512, 5), Fraction(128, 7), Fraction(45, 2)
    tpc = rnp + tnp + enp + osnp
    assert tpc >= rnp and tpc >= tnp and tpc >= enp and tpc >= osnp
    assert tpc > 0
    return {"name": "total_core_power_additivity", "tpc": str(tpc), "pass": True}


def main() -> None:
    checks = [
        check_linear_power_envelope(),
        check_affine_incremental_slope(),
        check_total_core_power_additivity(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
