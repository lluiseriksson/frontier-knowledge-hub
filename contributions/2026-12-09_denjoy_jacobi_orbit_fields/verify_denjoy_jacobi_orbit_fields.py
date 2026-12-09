#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10294 (DenjoyJacobiOrbitFields)."""

from fractions import Fraction
import hashlib
import json


def wronskian(v_curr: Fraction, v_next: Fraction, w_curr: Fraction, w_next: Fraction) -> Fraction:
    """Discrete symplectic Wronskian W_j = v_{j+1}*w_j - v_j*w_{j+1}."""
    return v_next * w_curr - v_curr * w_next


def step_jacobi(v_prev: Fraction, v_curr: Fraction, mult_j: Fraction) -> Fraction:
    """v_{j+1} = mult_j * v_j - v_{j-1}, where mult_j = 2 + phi'(x_j)."""
    return mult_j * v_curr - v_prev


def check_jacobi_wronskian_conservation() -> dict:
    # Check 1: Discrete symplectic invariance W_j == W_0 along arbitrary Jacobi multipliers
    multipliers = [Fraction(5, 2), Fraction(7, 3), Fraction(3, 2), Fraction(11, 5), Fraction(2, 1)]
    v = [Fraction(1, 1), Fraction(3, 2)]
    w = [Fraction(0, 1), Fraction(2, 3)]
    w0 = wronskian(v[0], v[1], w[0], w[1])
    assert w0 == Fraction(-2, 3)
    for m in multipliers:
        v.append(step_jacobi(v[-2], v[-1], m))
        w.append(step_jacobi(w[-2], w[-1], m))
        wj = wronskian(v[-2], v[-1], w[-2], w[-1])
        assert wj == w0
    return {"wronskian": str(w0), "v_final": str(v[-1]), "w_final": str(w[-1])}


def check_twist_map_area_preserving() -> dict:
    # Check 2: Exact Jacobian det(DF_phi) == 1 for F_phi(x, y) = (x + y, y + phi(x + y))
    # DF_phi = [[1, 1], [phi'(x+y), 1 + phi'(x+y)]]
    for dphi in [Fraction(-3, 4), Fraction(0, 1), Fraction(5, 3), Fraction(7, 2)]:
        det_df = Fraction(1, 1) * (Fraction(1, 1) + dphi) - Fraction(1, 1) * dphi
        assert det_df == Fraction(1, 1)
    # Also check inverse slope transport: g(x) = x + u(x), phi(x_j) = x_{j+1} - 2*x_j + x_{j-1}
    x = [Fraction(1, 5), Fraction(1, 2), Fraction(9, 10)]
    phi_mid = x[2] - 2 * x[1] + x[0]
    assert phi_mid == Fraction(1, 10)
    return {"det_df": "1", "phi_mid": str(phi_mid)}


def check_secant_slope_jacobi_quotient() -> dict:
    # Check 3: Exact secant difference h_j = z_j - y_j satisfies secant Jacobi recurrence
    # (z_{j+1}-2z_j+z_{j-1}) - (y_{j+1}-2y_j+y_{j-1}) = phi(z_j) - phi(y_j)
    # Test linear/quadratic phi(x) = x^2 - 1/3: (z_j^2 - y_j^2) = (z_j + y_j) * h_j
    y = [Fraction(1, 4), Fraction(1, 2)]
    z = [Fraction(1, 2), Fraction(1, 1)]
    phi = lambda u: u * u - Fraction(1, 3)
    for _ in range(3):
        y_next = 2 * y[-1] - y[-2] + phi(y[-1])
        z_next = 2 * z[-1] - z[-2] + phi(z[-1])
        y.append(y_next)
        z.append(z_next)
        h_prev, h_curr, h_next = z[-3] - y[-3], z[-2] - y[-2], z[-1] - y[-1]
        slope = (phi(z[-2]) - phi(y[-2])) / h_curr
        assert h_next + h_prev == (2 + slope) * h_curr
    return {"h_final": str(z[-1] - y[-1])}


def main() -> None:
    c1 = check_jacobi_wronskian_conservation()
    c2 = check_twist_map_area_preserving()
    c3 = check_secant_slope_jacobi_quotient()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
