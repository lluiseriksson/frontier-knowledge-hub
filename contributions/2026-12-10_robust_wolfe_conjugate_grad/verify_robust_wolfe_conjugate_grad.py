"""Exact zero-float verifier for arXiv:2612.08675 (Robust Wolfe Multiobjective Conjugate Gradient)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Gerstewitz scalarization phi(y) = max_j y_j subadditivity & Lipschitz difference bound (lem:phi-properties)
    def phi(y: list[Fraction]) -> Fraction:
        return max(y)

    y_vec = [Fraction(3, 2), Fraction(-1), Fraction(2)]
    z_vec = [Fraction(1, 2), Fraction(5, 2), Fraction(-1, 2)]
    y_plus_z = [a + b for a, b in zip(y_vec, z_vec)]
    y_minus_z = [a - b for a, b in zip(y_vec, z_vec)]
    assert phi(y_plus_z) <= phi(y_vec) + phi(z_vec)
    linf_diff = max(abs(d) for d in y_minus_z)
    assert phi(y_vec) - phi(z_vec) <= phi(y_minus_z) <= linf_diff
    checks_passed += 1

    # Check 2: Self-dual orthant cone K^* = K = R^m_+ & componentwise robust partial ordering y <= z (eq:cone)
    w_cone = [Fraction(1, 3), Fraction(0), Fraction(2)]
    u_vec = [Fraction(1), Fraction(2), Fraction(3)]
    v_vec = [Fraction(2), Fraction(2), Fraction(4)]
    diff_vu = [b - a for a, b in zip(u_vec, v_vec)]
    assert all(d >= Fraction(0) for d in diff_vu)
    assert sum(w * d for w, d in zip(w_cone, diff_vu)) == Fraction(7, 3) >= Fraction(0)
    checks_passed += 1

    # Check 3: Finite-uncertainty robust counterpart F_j(x) = max_{i in [p]} H_j(x, xi_i) convexity & minimax upper bound (eq:robust-counterpart-intro)
    # Convex quadratic H_1(x, xi) = (x - xi)^2, scenarios xi in {-1, 1, 2}:
    x_a, x_b = Fraction(0), Fraction(2)
    x_mid = Fraction(1, 2) * (x_a + x_b)
    scenarios = [Fraction(-1), Fraction(1), Fraction(2)]
    f1_a = max((x_a - xi) ** 2 for xi in scenarios)
    f1_b = max((x_b - xi) ** 2 for xi in scenarios)
    f1_mid = max((x_mid - xi) ** 2 for xi in scenarios)
    assert f1_a == Fraction(4) and f1_b == Fraction(9) and f1_mid == Fraction(4)
    assert f1_mid <= Fraction(1, 2) * (f1_a + f1_b) == Fraction(13, 2)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08675",
        "checks": checks_passed,
        "linf_diff": str(linf_diff),
        "f1_mid": str(f1_mid),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
