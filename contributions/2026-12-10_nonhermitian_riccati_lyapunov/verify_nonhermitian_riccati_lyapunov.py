"""Exact zero-float verifier for arXiv:2612.08563 (Non-Hermitian Random Lattice Riccati & Lyapunov)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Non-Hermitian Riccati continued-fraction map R_{n+1} = z - eps_n - 1 / R_n exact rational step (eq:riccati)
    z = Fraction(3)
    eps_seq = [Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4)]
    r_val = Fraction(2)
    traj = [r_val]
    for eps in eps_seq:
        r_val = z - eps - Fraction(1) / r_val
        traj.append(r_val)
    assert traj == [Fraction(2), Fraction(2), Fraction(17, 6), Fraction(163, 68)]
    assert all(r > Fraction(2) or r == Fraction(2) for r in traj)
    checks_passed += 1

    # Check 2: Weak-disorder second-order Lyapunov shift Delta gamma^(2)(z) < 0 (localization length increase!) (eq:weak_gamma_general)
    eps_sq_mean = Fraction(1, 4)
    z_real = Fraction(3)
    delta_gamma2 = -eps_sq_mean / (Fraction(2) * (z_real * z_real - Fraction(4)))
    assert delta_gamma2 == Fraction(-1, 40) < Fraction(0)
    # Since gamma(z) drops and lambda(z) = 1/gamma(z), localization length increases:
    gamma0 = Fraction(1)
    assert Fraction(1) / (gamma0 + delta_gamma2) == Fraction(40, 39) > Fraction(1)
    checks_passed += 1

    # Check 3: Fourth-order balanced moment contrast mu_4 = -1/60 (box) vs mu_4 = 24 (Laplace) (eq:balanced_fourth_moment, eq:fourth_order_balanced)
    w_mag = Fraction(1)
    denom4 = (z_real * z_real - Fraction(4)) ** 2  # 25
    dg4_box = -(Fraction(-1, 60) * (w_mag ** 4) / Fraction(4)) / denom4
    dg4_laplace = -(Fraction(24) * (w_mag ** 4) / Fraction(4)) / denom4
    assert dg4_box == Fraction(1, 6000) > Fraction(0)
    assert dg4_laplace == Fraction(-6, 25) < Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08563",
        "checks": checks_passed,
        "r_end": str(r_val),
        "delta_gamma2": str(delta_gamma2),
        "dg4_box": str(dg4_box),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
