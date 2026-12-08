"""Zero-float exact rational verification for arXiv:2612.11564 (GEAR-Nav Trajectory)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Origin-anchored trajectory x = (p_0, ..., p_{H-1}) with p_0 = (0, 0)
    traj = [
        (Fraction(0), Fraction(0)),
        (Fraction(1, 2), Fraction(1, 4)),
        (Fraction(1), Fraction(3, 4)),
        (Fraction(3, 2), Fraction(1)),
        (Fraction(2), Fraction(3, 2)),
    ]
    H = len(traj)
    assert traj[0] == (0, 0)
    diffs = [(traj[t + 1][0] - traj[t][0], traj[t + 1][1] - traj[t][1]) for t in range(H - 1)]
    assert sum(d[0] for d in diffs) == traj[-1][0] and sum(d[1] for d in diffs) == traj[-1][1]
    end_norm_sq = traj[-1][0] ** 2 + traj[-1][1] ** 2
    step_sum_sq = sum(d[0] ** 2 + d[1] ** 2 for d in diffs)
    # Discrete Cauchy-Schwarz: ||sum_{t=0}^{H-2} d_t||^2 <= (H - 1) * sum ||d_t||^2
    assert end_norm_sq <= (H - 1) * step_sum_sq
    checks += 3

    # 2. Waypoint linear interpolation preserves origin anchor p_0 = (0,0)
    traj_b = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(-1, 2)), (Fraction(2), Fraction(-1)), (Fraction(3), Fraction(0)), (Fraction(4), Fraction(1))]
    for tau in (Fraction(0), Fraction(1, 3), Fraction(2, 3), Fraction(1)):
        z_tau = [((1 - tau) * traj[t][0] + tau * traj_b[t][0], (1 - tau) * traj[t][1] + tau * traj_b[t][1]) for t in range(H)]
        assert z_tau[0] == (0, 0)
        # Flow velocity invariance
        if tau > 0:
            v_true = [(traj_b[t][0] - traj[t][0], traj_b[t][1] - traj[t][1]) for t in range(H)]
            z_step = [((z_tau[t][0] - traj[t][0]) / tau, (z_tau[t][1] - traj[t][1]) / tau) for t in range(H)]
            assert z_step == v_true
        checks += 1

    certs.append({"end_norm_sq": str(end_norm_sq), "step_cs_bound": str((H - 1) * step_sum_sq), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
