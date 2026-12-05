#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.37697:
LeanSafeHRC: Verified Executable Runtime Safety Monitoring for Human-Robot Collaboration.
"""

from __future__ import annotations

import hashlib
import json


RISK_ORDER = ("safe", "warning", "danger", "emergency")
RISK_RANK = {r: i for i, r in enumerate(RISK_ORDER)}
ACTION_ORDER = ("continueOperation", "reduceSpeed", "protectiveStop", "emergencyStop")
ACTION_SEV = {a: i for i, a in enumerate(ACTION_ORDER)}


def base_risk(
    human_present: bool,
    dist: int,
    stop_dist: int,
    warn_dist: int,
) -> str:
    if not human_present:
        return "safe"
    if dist <= stop_dist:
        return "danger"
    if dist <= warn_dist:
        return "warning"
    return "safe"


def upgrade_risk(
    base: str,
    emergency: bool,
    force: int,
    max_force: int,
    vel: int,
    max_vel: int,
) -> str:
    r = RISK_RANK[base]
    if emergency:
        r = max(r, RISK_RANK["emergency"])
    if force > max_force:
        r = max(r, RISK_RANK["danger"])
    if vel > max_vel:
        r = max(r, RISK_RANK["warning"])
    return RISK_ORDER[r]


def allowed_bool(risk: str, action: str) -> bool:
    return ACTION_SEV[action] >= RISK_RANK[risk]


def min_permissible_action(risk: str) -> str:
    return ACTION_ORDER[RISK_RANK[risk]]


def check_case_study_s1_s7() -> dict[str, int]:
    """Verify Table 3 scenarios S1-S7 and Tab. 2 policy matrix."""
    checks = 0
    stop_d, warn_d, max_v, max_f = 50, 150, 100, 40

    # Verify Table 2 4x4 policy upper-triangular pattern
    for ri, r in enumerate(RISK_ORDER):
        for ai, a in enumerate(ACTION_ORDER):
            checks += 1
            assert allowed_bool(r, a) == (ai >= ri)

    scenarios = [
        # (name, human_present, dist, vel, force, emergency, exp_risk, exp_action)
        ("S1", False, 200, 80, 20, False, "safe", "continueOperation"),
        ("S2", True, 200, 80, 20, False, "safe", "continueOperation"),
        ("S3", True, 120, 80, 20, False, "warning", "reduceSpeed"),
        ("S4", True, 200, 120, 20, False, "warning", "reduceSpeed"),
        ("S5", True, 40, 80, 20, False, "danger", "protectiveStop"),
        ("S6", True, 200, 80, 60, False, "danger", "protectiveStop"),
        ("S7", True, 200, 80, 20, True, "emergency", "emergencyStop"),
    ]
    for _, hp, d, v, f, em, er, ea in scenarios:
        br = base_risk(hp, d, stop_d, warn_d)
        rr = upgrade_risk(br, em, f, max_f, v, max_v)
        act = min_permissible_action(rr)
        checks += 2
        assert rr == er
        assert act == ea

    return {"scenario_checks": checks}


def check_exhaustive_monitor_theorems() -> dict[str, int]:
    """Exhaustively verify Theorems 1, 2, 3 and upgradeRisk monotonicity across discrete state grid."""
    checks = 0
    stop_d, warn_d, max_v, max_f = 50, 150, 100, 40
    dists = (30, 50, 100, 150, 200)
    vels = (50, 100, 130)
    forces = (20, 40, 70)

    for hp in (False, True):
        for d in dists:
            for v in vels:
                for f in forces:
                    for em in (False, True):
                        br = base_risk(hp, d, stop_d, warn_d)
                        rr = upgrade_risk(br, em, f, max_f, v, max_v)
                        act = min_permissible_action(rr)

                        # Risk escalation monotonicity
                        checks += 4
                        assert RISK_RANK[rr] >= RISK_RANK[br]
                        # Thm 1: Policy Soundness
                        assert allowed_bool(rr, act)
                        # Thm 2: Safe Continuation iff safe
                        assert (act == "continueOperation") == (rr == "safe")
                        # Thm 3: Minimal Intervention among all permissible actions
                        for cand in ACTION_ORDER:
                            if allowed_bool(rr, cand):
                                assert ACTION_SEV[act] <= ACTION_SEV[cand]

                        # Monotonicity under worsening conditions (add emergency or exceed limits)
                        rr_em = upgrade_risk(br, True, f, max_f, v, max_v)
                        rr_hi = upgrade_risk(br, em, max_f + 10, max_f, max_v + 10, max_v)
                        checks += 2
                        assert RISK_RANK[rr_em] >= RISK_RANK[rr]
                        assert RISK_RANK[rr_hi] >= RISK_RANK[rr]

    return {"exhaustive_checks": checks}


def main() -> None:
    r1 = check_case_study_s1_s7()
    r2 = check_exhaustive_monitor_theorems()

    total_checks = r1["scenario_checks"] + r2["exhaustive_checks"]
    summary = {
        "arxiv_id": "2611.37697",
        "title": "LeanSafeHRC: Verified Executable Runtime Safety Monitoring for Human-Robot Collaboration",
        "scenario_checks": r1["scenario_checks"],
        "exhaustive_checks": r2["exhaustive_checks"],
        "total_checks": total_checks,
        "status": "ALL_PASS",
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()

    print(f"SCENARIO_CHECKS={r1['scenario_checks']}")
    print(f"EXHAUSTIVE_CHECKS={r2['exhaustive_checks']}")
    print(f"TOTAL_CHECKS={total_checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
