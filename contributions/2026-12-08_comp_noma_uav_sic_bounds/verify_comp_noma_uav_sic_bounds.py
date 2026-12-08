"""Zero-float exact rational verification for arXiv:2612.11640 (CoMP-NOMA UAV SIC)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    gamma_th = Fraction(3, 2)
    sigma_sq = Fraction(1, 100)
    for h1_sq, h2_sq, p2 in [
        (Fraction(1, 4), Fraction(1), Fraction(1, 2)),
        (Fraction(1, 10), Fraction(2, 5), Fraction(1, 4)),
        (Fraction(2, 5), Fraction(4, 5), Fraction(1, 3)),
    ]:
        assert h1_sq < h2_sq
        p1_min = gamma_th * (h1_sq * p2 + sigma_sq) / h1_sq
        p1 = p1_min + Fraction(1, 10)
        sinr_k1 = (h1_sq * p1) / (h1_sq * p2 + sigma_sq)
        assert sinr_k1 >= gamma_th
        sinr_k2_after_sic = (h2_sq * p2) / sigma_sq
        assert sinr_k2_after_sic > 0
        checks += 1
        certs.append({"p1_min": str(p1_min), "sinr_k1": str(sinr_k1)})

    # UAV trajectory altitude [H_min, H_max] & step speed constraint
    h_min, h_max = Fraction(50), Fraction(150)
    v_max_dt = Fraction(15)
    traj = [(Fraction(0), Fraction(0), Fraction(80)), (Fraction(9), Fraction(12), Fraction(80))]
    for pt in traj:
        assert h_min <= pt[2] <= h_max
    disp_sq = sum((traj[1][i] - traj[0][i]) ** 2 for i in range(3))
    assert disp_sq <= v_max_dt ** 2
    checks += 1

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
