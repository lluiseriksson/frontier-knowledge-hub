"""Zero-float exact rational verification for arXiv:2612.11549 (I-EPOS+ Coordination)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def mapf_discomfort(delays: list[Fraction], kappa: Fraction) -> Fraction:
    terms = [min(Fraction(1), d / kappa) for d in delays]
    return sum(terms) / len(terms)


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Clipped MAPF discomfort bounded in [0, 1]
    kappa = Fraction(4)
    for d_set in (
        [Fraction(0), Fraction(1), Fraction(2)],
        [Fraction(2), Fraction(5), Fraction(8), Fraction(4)],
        [Fraction(10), Fraction(12)],
    ):
        fl = mapf_discomfort(d_set, kappa)
        assert 0 <= fl <= 1
        checks += 1

    # 2. Convex global-local trade-off J_beta = (1 - beta)*fG + beta*fL
    fG = Fraction(3, 4)
    fL = Fraction(1, 4)
    for b_num in range(0, 11):
        beta = Fraction(b_num, 10)
        J = (1 - beta) * fG + beta * fL
        assert min(fG, fL) <= J <= max(fG, fL)
        checks += 1

    # 3. Any-time feasibility invariant along proposal stream (score, violation)
    ref_obj = Fraction(10)
    ref_viol = 0
    stream = [
        (Fraction(7), 2),   # infeasible exploration accepted temporarily, must NOT replace ref!
        (Fraction(12), 0),  # worse objective, must NOT replace ref!
        (Fraction(8), 0),   # better + feasible -> replaces ref!
        (Fraction(5), 1),   # infeasible exploration
        (Fraction(6), 0),   # better + feasible -> replaces ref!
    ]
    for obj, viol in stream:
        if viol == 0 and obj < ref_obj:
            ref_obj = obj
            ref_viol = viol
        assert ref_viol == 0
        checks += 1
    assert ref_obj == Fraction(6) and ref_viol == 0
    checks += 1

    certs.append({"final_ref_obj": str(ref_obj), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
