"""Exact-Q verifier for arXiv:2612.10906 (Born-Oppenheimer Harmonic Hessian Potential)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10906"
TITLE = "Study of nuclear quantum effects in Watson-Crick base pairs"


def check_harmonic_hessian_lower_bound() -> dict:
    # Eq. (eq:Vh): V(R) = V0 + 1/2 * (R - R0)^T H (R - R0) >= V0 for diagonal/PSD H
    v0 = Fraction(-452, 10)
    h_diag = [Fraction(3, 2), Fraction(5, 4), Fraction(2)]
    disps = [
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(1, 5), Fraction(-1, 10), Fraction(1, 4)],
        [Fraction(-1, 5), Fraction(1, 10), Fraction(-1, 4)],
        [Fraction(2, 5), Fraction(-1, 5), Fraction(1, 2)],
    ]
    vals = []
    for d in disps:
        quad = sum(hi * di * di for hi, di in zip(h_diag, d))
        v = v0 + Fraction(1, 2) * quad
        assert v >= v0
        vals.append(str(v))
    assert vals[0] == str(v0)
    assert vals[1] == vals[2]  # parity invariance V(R0 - d) == V(R0 + d)
    # 2x displacement scales curvature delta by 4
    assert (Fraction(vals[3]) - v0) == 4 * (Fraction(vals[1]) - v0)
    return {"name": "harmonic_hessian_lower_bound", "v_vals": vals, "pass": True}


def check_coupled_2d_psd_hessian() -> dict:
    # 2x2 Hessian H = [[a, b], [b, c]] is PSD iff a >= 0, c >= 0, a*c >= b^2
    mats = [
        (Fraction(4), Fraction(2), Fraction(3)),
        (Fraction(5, 2), Fraction(-3, 2), Fraction(2)),
    ]
    dx, dy = Fraction(1, 3), Fraction(-1, 4)
    energies = []
    for a, b, c in mats:
        assert a * c - b * b >= 0
        q = a * dx * dx + 2 * b * dx * dy + c * dy * dy
        assert q >= 0
        energies.append(str(q))
    return {"name": "coupled_2d_psd_hessian", "energies": energies, "pass": True}


def check_zero_point_energy_sum() -> dict:
    # Exact rational ZPE = 1/2 sum hbar * omega_i scales linearly with isotope mass inverse sqrt surrogate
    freqs = [Fraction(3400), Fraction(1650), Fraction(1100), Fraction(780)]
    zpe_h = Fraction(1, 2) * sum(freqs)
    # Deuteration reduces vibrational frequency omega_D < omega_H => ZPE_D < ZPE_H
    freqs_d = [Fraction(2450), Fraction(1210), Fraction(820), Fraction(590)]
    zpe_d = Fraction(1, 2) * sum(freqs_d)
    assert 0 < zpe_d < zpe_h
    return {"name": "zero_point_energy_sum", "zpe_h": str(zpe_h), "zpe_d": str(zpe_d), "pass": True}


def main() -> None:
    checks = [
        check_harmonic_hessian_lower_bound(),
        check_coupled_2d_psd_hessian(),
        check_zero_point_energy_sum(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
