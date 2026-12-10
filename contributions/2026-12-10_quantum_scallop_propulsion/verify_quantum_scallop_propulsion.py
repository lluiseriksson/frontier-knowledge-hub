"""Exact zero-float verifier for arXiv:2612.08688 (Quantum-Controlled Scallop Propulsion)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Discrete Stokes/Green geometric phase loop integral = curvature * area (eq:F_mech, eq:deltaX_core)
    # Bilinear gauge fields A_1(th1, th2) = -G * b1 * th2, A_2(th1, th2) = -G * b2 * th1?
    # Note paper eq:F_mech uses F_12 = d_{th1} A_2 - d_{th2} A_1 = (d_{th2} G) B_1 - (d_{th1} G) B_2!
    # Take G(th1, th2) = g1 * th1 + g2 * th2 with constants g1, g2, B1, B2; A_i = -G * B_i =>
    # d_1 A_2 - d_2 A_1 = -g1 * B_2 - (-g2 * B_1) = g2 * B_1 - g1 * B_2 == const F_12!
    # Integrate around closed rectangle [0, W] x [0, H] counterclockwise:
    g1, g2 = Fraction(3, 2), Fraction(5, 2)
    b1, b2 = Fraction(1), Fraction(4, 3)
    w_loop, h_loop = Fraction(2), Fraction(3)
    # Bottom edge (th2=0, th1: 0->W): int_0^W -(g1*t)*b1 dt = -(1/2)*g1*b1*W^2
    # Right edge (th1=W, th2: 0->H): int_0^H -(g1*W + g2*s)*b2 ds = -g1*b2*W*H - (1/2)*g2*b2*H^2
    # Top edge (th2=H, th1: W->0): + int_0^W (g1*t + g2*H)*b1 dt = (1/2)*g1*b1*W^2 + g2*b1*W*H
    # Left edge (th1=0, th2: H->0): + int_0^H (g2*s)*b2 ds = (1/2)*g2*b2*H^2
    edge_bot = -Fraction(1, 2) * g1 * b1 * w_loop * w_loop
    edge_right = -g1 * b2 * w_loop * h_loop - Fraction(1, 2) * g2 * b2 * h_loop * h_loop
    edge_top = Fraction(1, 2) * g1 * b1 * w_loop * w_loop + g2 * b1 * w_loop * h_loop
    edge_left = Fraction(1, 2) * g2 * b2 * h_loop * h_loop
    delta_x_loop = edge_bot + edge_right + edge_top + edge_left
    f12_mech = g2 * b1 - g1 * b2
    delta_x_area = f12_mech * w_loop * h_loop
    assert delta_x_loop == delta_x_area == Fraction(3)
    checks_passed += 1

    # Check 2: Force-free drag ratio G = zeta_{Xx} / zeta_{XX} velocity conservation (eq:G_general)
    zeta_xx = Fraction(6)
    zeta_x_small = Fraction(3, 2)
    g_ratio = zeta_x_small / zeta_xx
    dx_dot, l1, dth1 = Fraction(4), Fraction(3), Fraction(-1, 2)
    x_big_dot = -g_ratio * dx_dot - (l1 / zeta_xx) * dth1
    residual_force = -zeta_xx * x_big_dot - zeta_x_small * dx_dot - l1 * dth1
    assert residual_force == Fraction(0)
    assert x_big_dot == Fraction(-3, 4)
    checks_passed += 1

    # Check 3: Zwanzig bath harmonic oscillator nonnegativity & square-completion shift (eq:generalized_zwanzig_bath)
    m_ka, omega_ka = Fraction(2), Fraction(3, 2)
    q_ka, p_ka, phi_ka = Fraction(1), Fraction(-2), Fraction(9, 2)
    shift_eq = phi_ka / (m_ka * omega_ka * omega_ka)
    h_mode = (p_ka * p_ka) / (Fraction(2) * m_ka) + (m_ka * omega_ka * omega_ka / Fraction(2)) * ((q_ka - shift_eq) ** 2)
    assert shift_eq == Fraction(1)
    assert h_mode == Fraction(1) >= Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08688",
        "checks": checks_passed,
        "delta_x": str(delta_x_loop),
        "h_mode": str(h_mode),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
