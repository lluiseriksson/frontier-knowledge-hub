"""Exact zero-float verifier for arXiv:2612.08875 (Nuclear Optical Potential CMR)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Uniformly charged sphere Coulomb C^1 matching & zero external tail V_tilde == 0 (eq:tildeV)
    z1_z2_e2 = Fraction(24)
    r_c = Fraction(3)

    def v_c(r: Fraction) -> Fraction:
        if r <= r_c:
            return z1_z2_e2 / (Fraction(2) * r_c) * (Fraction(3) - (r * r) / (r_c * r_c))
        return z1_z2_e2 / r

    def dv_c(r: Fraction) -> Fraction:
        if r <= r_c:
            return -z1_z2_e2 * r / (r_c ** 3)
        return -z1_z2_e2 / (r * r)

    assert v_c(r_c) == z1_z2_e2 / r_c
    assert dv_c(r_c) == -z1_z2_e2 / (r_c * r_c)
    assert v_c(Fraction(0)) == Fraction(3, 2) * (z1_z2_e2 / r_c)
    # Short-range remainder V_tilde(r) = V_C(r) - V_C^{point}(r) vanishes identically outside R_C!
    for r_out in (Fraction(4), Fraction(5), Fraction(9, 2)):
        v_tilde_c = v_c(r_out) - (z1_z2_e2 / r_out)
        assert v_tilde_c == Fraction(0)
    checks_passed += 1

    # Check 2: Woods-Saxon surface peaking 4*f_s*(1 - f_s) == 1 - (2*f_s - 1)^2 <= 1 (eq:opt)
    w_v, w_s = Fraction(5), Fraction(3)
    for t in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4)):
        f_s = Fraction(1) / (Fraction(1) + t)
        surf = Fraction(4) * f_s * (Fraction(1) - f_s)
        assert surf == Fraction(1) - (Fraction(2) * f_s - Fraction(1)) ** 2 <= Fraction(1)
        if t == Fraction(1):
            assert surf == Fraction(1) and f_s == Fraction(1, 2)
    checks_passed += 1

    # Check 3: Absorptive imaginary optical flux negativity -W_v*f_w - 4*W_s*f_s*(1 - f_s) <= 0 (eq:opt, eq:sch)
    f_w_vals = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)]
    f_s_vals = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)]
    psi_sq = [Fraction(1), Fraction(4), Fraction(2)]
    imag_expect = -sum(
        (w_v * fw + Fraction(4) * w_s * fs * (Fraction(1) - fs)) * p2
        for fw, fs, p2 in zip(f_w_vals, f_s_vals, psi_sq)
    )
    assert imag_expect < Fraction(0)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08875",
        "checks": checks_passed,
        "v_c_origin": str(v_c(Fraction(0))),
        "imag_expect": str(imag_expect),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
