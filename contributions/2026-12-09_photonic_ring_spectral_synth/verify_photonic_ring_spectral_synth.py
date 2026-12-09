#!/usr/bin/env python3
"""Exact-rational verifier for arXiv:2612.10367 (PhotonicRingSpectralSynth)."""

from fractions import Fraction
import hashlib
import json


def coupler_apply_sq_norm(t: Fraction, k: Fraction, a: tuple, b: tuple) -> tuple:
    """Apply C(k) = [[t, i*k], [i*k, t]] to complex pairs a=(ar, ai), b=(br, bi)."""
    ar, ai = a
    br, bi = b
    # out1 = t*(ar + i*ai) + i*k*(br + i*bi) = (t*ar - k*bi) + i*(t*ai + k*br)
    out1 = (t * ar - k * bi, t * ai + k * br)
    # out2 = i*k*(ar + i*ai) + t*(br + i*bi) = (t*br - k*ai) + i*(k*ar + t*bi)
    out2 = (t * br - k * ai, k * ar + t * bi)
    n1 = out1[0] * out1[0] + out1[1] * out1[1]
    n2 = out2[0] * out2[0] + out2[1] * out2[1]
    return n1 + n2, out1, out2


def ring_transfer_real_phase(t_r: Fraction, a: Fraction, sign: int) -> Fraction:
    """All-pass ring transfer r = (t_r - a*sign) / (1 - t_r*a*sign) at e^{i theta} = +/-1."""
    assert sign in (-1, 1)
    assert t_r * a * sign != Fraction(1, 1)
    return (t_r - a * sign) / (Fraction(1, 1) - t_r * a * sign)


def mse_transmission(t_sq: list, targets: list) -> Fraction:
    """Exact MSE = (1/M) sum_j (|T(lambda_j)|^2 - y_j)^2."""
    assert len(t_sq) == len(targets) and len(t_sq) > 0
    return sum((x - y) ** 2 for x, y in zip(t_sq, targets)) / Fraction(len(t_sq), 1)


def check_coupler_unitarity() -> dict:
    # Check 1: Pythagorean coupler k = 3/5, t = 4/5 preserves total optical power
    k, t = Fraction(3, 5), Fraction(4, 5)
    assert t * t + k * k == Fraction(1, 1)
    a = (Fraction(2, 1), Fraction(-1, 2))
    b = (Fraction(1, 3), Fraction(3, 4))
    in_pow = a[0] ** 2 + a[1] ** 2 + b[0] ** 2 + b[1] ** 2
    out_pow, out1, out2 = coupler_apply_sq_norm(t, k, a, b)
    assert in_pow == out_pow == Fraction(709, 144)
    return {"in_pow": str(in_pow), "out_pow": str(out_pow)}


def check_ring_critical_coupling_and_passivity() -> dict:
    # Check 2: Ring critical coupling (t_r = a -> r = 0 at theta = 0) & |r|^2 <= 1 passivity
    t_r = Fraction(4, 5)
    r_crit = ring_transfer_real_phase(t_r, Fraction(4, 5), 1)
    r_anti = ring_transfer_real_phase(t_r, Fraction(3, 5), -1)
    r_res = ring_transfer_real_phase(t_r, Fraction(3, 5), 1)
    assert r_crit == Fraction(0, 1)
    assert r_res == Fraction(5, 13) and r_res ** 2 < Fraction(1, 1)
    assert r_anti == Fraction(35, 37) and r_anti ** 2 < Fraction(1, 1)
    # 1 - r^2 = (1 - t_r^2)(1 - a^2) / (1 - t_r*a*sign)^2
    expected_gap = ((1 - t_r ** 2) * (1 - Fraction(3, 5) ** 2)) / ((1 - t_r * Fraction(3, 5)) ** 2)
    assert Fraction(1, 1) - r_res ** 2 == expected_gap
    return {"r_crit": str(r_crit), "r_res": str(r_res), "r_anti": str(r_anti)}


def check_spectral_mse_bounds() -> dict:
    # Check 3: Exact nonnegativity & zero characterization of spectral MSE
    y = [Fraction(1, 2), Fraction(4, 5), Fraction(1, 4), Fraction(9, 10)]
    t_exact = list(y)
    t_approx = [Fraction(2, 5), Fraction(3, 5), Fraction(1, 2), Fraction(7, 10)]
    mse_0 = mse_transmission(t_exact, y)
    mse_a = mse_transmission(t_approx, y)
    # [( -1/10)^2 + (-1/5)^2 + (1/4)^2 + (-1/5)^2] / 4 = [1/100 + 4/100 + 1/16 + 4/100]/4 = (9/100 + 1/16)/4 = (61/400)/4 = 61/1600
    assert mse_0 == Fraction(0, 1) and mse_a == Fraction(61, 1600) > Fraction(0, 1)
    return {"mse_0": str(mse_0), "mse_a": str(mse_a)}


def main() -> None:
    c1 = check_coupler_unitarity()
    c2 = check_ring_critical_coupling_and_passivity()
    c3 = check_spectral_mse_bounds()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True, separators=(",", ":"))
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
