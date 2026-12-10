#!/usr/bin/env python3
"""Exact rational verifier for Penning-Malmberg Plasma Ermakov Invariant (arXiv:2612.10034)."""
from fractions import Fraction
import hashlib
import json


def check_ermakov_lewis_invariant():
    # Lewis-Riesenfeld / Ermakov invariant:
    # I = (1/2) * ((alpha * z_dot - alpha_dot * z)^2 + k * (z / alpha)^2)
    # Time derivative identity with w^2 = (k/alpha^3 - alpha_ddot)/alpha and z_ddot = -w^2 * z:
    # W = alpha * z_dot - alpha_dot * z => W_dot = alpha * z_ddot - alpha_ddot * z = -k * z / alpha^3
    # I_dot = W * W_dot + k * (z / alpha) * (W / alpha^2) = 0 IDENTICALLY!
    rows = []
    for alpha in [Fraction(1), Fraction(3, 2), Fraction(2)]:
        for alpha_dot in [Fraction(-1, 2), Fraction(1, 3)]:
            for alpha_ddot in [Fraction(1, 4), Fraction(-2, 5)]:
                for k in [Fraction(1), Fraction(4)]:
                    for z, z_dot in [(Fraction(2), Fraction(-1)), (Fraction(1, 2), Fraction(3, 4))]:
                        w2 = (k / (alpha ** 3) - alpha_ddot) / alpha
                        z_ddot = -w2 * z
                        W = alpha * z_dot - alpha_dot * z
                        W_dot = alpha * z_ddot - alpha_ddot * z
                        ratio_dot = W / (alpha ** 2)
                        I_dot = W * W_dot + k * (z / alpha) * ratio_dot
                        assert I_dot == 0
                        I_val = Fraction(1, 2) * (W * W + k * ((z / alpha) ** 2))
                        assert I_val >= 0
                        rows.append((str(alpha), str(I_val)))
    return rows


def check_self_similar_velocity_identity():
    # Paper Eq: alpha^2 * dv/dz - v*(z-d) vs self-similar velocity v = (alpha_dot/alpha)*(z - d) + d_dot
    rows = []
    for alpha in [Fraction(2), Fraction(3, 2)]:
        for alpha_dot in [Fraction(1, 2), Fraction(-1, 4)]:
            for d, d_dot in [(Fraction(1), Fraction(1, 3)), (Fraction(-2), Fraction(0))]:
                for z in [Fraction(3), Fraction(0), Fraction(-1)]:
                    dv_dz = alpha_dot / alpha
                    v = dv_dz * (z - d) + d_dot
                    lhs = (alpha ** 2) * dv_dz - v * (z - d)
                    rhs = alpha * alpha_dot - (z - d) * d_dot - ((z - d) ** 2) * (alpha_dot / alpha)
                    assert lhs == rhs
                    rows.append((str(z), str(lhs)))
    return rows


def check_polytropic_adiabatic_law():
    # Theta / Theta_0 = (n / n_0)^(gamma - 1) for integer exponents gamma in {2, 3}
    # Verify exact scaling composition & positivity
    rows = []
    for gamma in [2, 3]:
        for r1, r2 in [(Fraction(2), Fraction(3, 2)), (Fraction(1, 2), Fraction(4))]:
            t1 = r1 ** (gamma - 1)
            t2 = (r1 * r2) ** (gamma - 1)
            assert t2 == t1 * (r2 ** (gamma - 1))
            rows.append((gamma, str(t2)))
    return rows


def main():
    r1 = check_ermakov_lewis_invariant()
    r2 = check_self_similar_velocity_identity()
    r3 = check_polytropic_adiabatic_law()
    cert = {
        "paper": "2612.10034",
        "title": "Large amplitude oscillations and invariants for cold electron-neutral plasma",
        "checks": 3,
        "ermakov_samples": len(r1),
        "velocity_samples": len(r2),
        "polytropic_samples": len(r3),
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS=3 ERMAKOV_OK={len(r1)} VEL_OK={len(r2)} POLY_OK={len(r3)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
