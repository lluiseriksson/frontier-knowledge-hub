"""Exact zero-float verifier for arXiv:2612.15492 (3+1 Small Satellite Actuator Control)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cross(a: tuple[Fraction, Fraction, Fraction], b: tuple[Fraction, Fraction, Fraction]) -> tuple[Fraction, Fraction, Fraction]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a: tuple[Fraction, Fraction, Fraction], b: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def det3(c1: tuple[Fraction, Fraction, Fraction], c2: tuple[Fraction, Fraction, Fraction], c3: tuple[Fraction, Fraction, Fraction]) -> Fraction:
    return dot(c1, cross(c2, c3))


def main() -> None:
    checks_passed = 0

    # Check 1: Pure magnetorquer torque tau_m = m x B satisfies tau_m . B == 0 (rank <= 2, 3+0 underactuated) (eq:mtq_torque)
    b_vec = (Fraction(3, 10), Fraction(-2, 5), Fraction(1, 2))
    m_cmd = (Fraction(7, 4), Fraction(-1, 3), Fraction(5, 6))
    tau_m = cross(m_cmd, b_vec)
    assert dot(tau_m, b_vec) == Fraction(0)
    assert dot(tau_m, m_cmd) == Fraction(0)
    checks_passed += 1

    # Check 2: 3+1 combined architecture T_m(B) + T_w achieves full 3-axis rank when wheel axis a_w . B != 0 (eq:combined_torque_set)
    u1 = (Fraction(1), Fraction(0), Fraction(0))
    u2 = (Fraction(0), Fraction(1), Fraction(0))
    t1 = cross(u1, b_vec)
    t2 = cross(u2, b_vec)
    a_w = (Fraction(0), Fraction(0), Fraction(1))  # single reaction wheel on Z axis
    d_val = det3(t1, t2, a_w)
    # t1 x t2 = (u1 x B) x (u2 x B) = ((u1 x u2) . B) B = B_z * B -> det = B_z^2 = 1/4 != 0!
    assert dot(a_w, b_vec) == Fraction(1, 2)
    assert d_val == Fraction(1, 4) != Fraction(0)
    checks_passed += 1

    # Check 3: Discrete wheel momentum balance and box constraint feasibility across co-allocation step (eq:rw_torque)
    h0 = Fraction(3, 10)
    dt = Fraction(1, 5)
    u_w = Fraction(-1, 2)
    tau_unload = Fraction(1, 4)
    h1 = h0 + dt * (u_w - tau_unload)
    assert h1 == Fraction(3, 20)
    assert Fraction(-1) <= u_w <= Fraction(1)
    assert abs(h1) < h0  # desaturation successfully reduced stored momentum
    checks_passed += 1

    cert = {
        "arxiv": "2612.15492",
        "det3": str(d_val),
        "h1": str(h1),
        "checks": checks_passed,
    }
    digest = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
