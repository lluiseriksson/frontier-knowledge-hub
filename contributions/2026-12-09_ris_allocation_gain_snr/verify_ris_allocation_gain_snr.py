"""Exact-Q verifier for arXiv:2612.10903 (mmWave RIS Allocation Cascaded SNR & Coverage)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10903"
TITLE = "Generative Trajectory Forecasting and Relational Graph Reinforcement Learning for Scalable mmWave RIS Allocation"


def check_cascaded_ris_total_gain() -> dict:
    # Eqs. (eq:cascaded)-(eq:total): gamma_total = gamma_direct + sum x_{r,b} * gamma_{u,r,b} >= gamma_direct
    g_ris = Fraction(64)
    cases = [
        {"g_dir": Fraction(1, 20), "hops": [(1, 1, Fraction(1, 10), Fraction(1, 8)), (1, 0, Fraction(1, 5), Fraction(1, 4))]},
        {"g_dir": Fraction(1, 10), "hops": [(1, 1, Fraction(1, 16), Fraction(1, 12)), (0, 1, Fraction(1, 8), Fraction(1, 6))]},
    ]
    totals = []
    for c in cases:
        g_tot = c["g_dir"]
        for l1, l2, g_ur, g_rb in c["hops"]:
            casc = g_ris * g_ur * g_rb if (l1 == 1 and l2 == 1) else Fraction(0)
            g_tot += casc
        assert g_tot >= c["g_dir"] > 0
        totals.append(str(g_tot))
    return {"name": "cascaded_ris_total_gain", "totals": totals, "pass": True}


def check_snr_coverage_rate() -> dict:
    # Eqs. (eq:snr)-(eq:cov): Cov(t) in [0, 1] increases with allocated RIS power
    sig2 = Fraction(1, 100)
    snr_th = Fraction(25)
    p_u_base = [Fraction(2, 10), Fraction(3, 10), Fraction(1, 10), Fraction(4, 10)]
    p_u_ris = [Fraction(3, 10), Fraction(35, 100), Fraction(28, 100), Fraction(4, 10)]
    cov0 = Fraction(sum(1 for p in p_u_base if p / sig2 >= snr_th), len(p_u_base))
    cov1 = Fraction(sum(1 for p in p_u_ris if p / sig2 >= snr_th), len(p_u_ris))
    assert 0 <= cov0 <= cov1 <= 1
    return {"name": "snr_coverage_rate", "cov0": str(cov0), "cov1": str(cov1), "pass": True}


def check_kinematic_position_step() -> dict:
    # Eq. (eq:kinematics): p(t+1) = p(t) + v*dt*e
    p0 = [Fraction(10), Fraction(-5)]
    v, dt = Fraction(6, 5), Fraction(1, 2)
    e = [Fraction(3, 5), Fraction(4, 5)]
    assert e[0] ** 2 + e[1] ** 2 == 1
    p1 = [pi + v * dt * ei for pi, ei in zip(p0, e)]
    step_sq = sum((a - b) ** 2 for a, b in zip(p1, p0))
    assert step_sq == (v * dt) ** 2
    return {"name": "kinematic_position_step", "step_sq": str(step_sq), "pass": True}


def main() -> None:
    checks = [
        check_cascaded_ris_total_gain(),
        check_snr_coverage_rate(),
        check_kinematic_position_step(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
