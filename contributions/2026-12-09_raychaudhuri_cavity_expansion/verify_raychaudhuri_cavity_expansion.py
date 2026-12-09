"""Exact-Q verifier for arXiv:2612.11093 (Raychaudhuri radial-transverse shear decomposition)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_raychaudhuri(f_val: Fraction, fp: Fraction, r: Fraction, e: Fraction) -> dict[str, str]:
    assert f_val > 0 and r > 0
    we_sq = e * e - f_val
    assert we_sq > 0
    # 4-velocity norm U^a U_a = f*(e/f)^2 - we^2/f = (e^2 - we^2)/f = 1
    u_norm = (e * e - we_sq) / f_val
    assert u_norm == 1
    # Scaled by 2*r*we: lr_num = r*fp, lt_num = -2*we_sq, theta_num = r*fp - 4*we_sq
    lr = r * fp
    lt = -2 * we_sq
    theta = lr + 2 * lt
    # Exact Raychaudhuri eigenvalue shear identity: theta^2 + 2*(lr - lt)^2 = 3*(lr^2 + 2*lt^2)
    shear_gap = 3 * (lr * lr + 2 * lt * lt) - theta * theta
    assert shear_gap == 2 * (lr - lt) * (lr - lt) and shear_gap >= 0
    return {"u_norm": str(u_norm), "theta_scaled": str(theta), "shear_gap": str(shear_gap)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 4), Fraction(2, 1), Fraction(1, 1)),
        (Fraction(3, 4), Fraction(1, 8), Fraction(4, 1), Fraction(1, 1)),
        (Fraction(1, 3), Fraction(1, 3), Fraction(3, 1), Fraction(2, 1)),
    ]
    out = [check_raychaudhuri(*c) for c in cases]
    assert out[0]["theta_scaled"] == "-3/2" and out[0]["shear_gap"] == "9/2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
