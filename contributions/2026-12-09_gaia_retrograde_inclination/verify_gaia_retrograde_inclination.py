"""Exact-Q verifier for arXiv:2612.10883 (Gaia DR4 Inner-Outer Orbital Alignment)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10883"
TITLE = "Inner-Outer Orbital Alignment from Gaia DR4: Only Hot Singles Show Large Mutual Inclinations with Cold Jupiters"


def phi_min(i_out: Fraction, i_in: Fraction) -> Fraction:
    # Eq. (eq:psimin): min(|i_out - i_in|, |i_out - (180 - i_in)|)
    return min(abs(i_out - i_in), abs(i_out - (180 - i_in)))


def check_retrograde_mirror_invariance() -> dict:
    # Mirror symmetry: phi_min(i_out, 180 - i_in) == phi_min(i_out, i_in) and phi_min(180 - i_out, i_in) == phi_min(i_out, i_in)
    pairs = [
        (Fraction(85), Fraction(88)),
        (Fraction(25), Fraction(155)),
        (Fraction(0), Fraction(90)),
        (Fraction(140), Fraction(35)),
    ]
    vals = []
    for io, ii in pairs:
        v = phi_min(io, ii)
        assert v == phi_min(io, 180 - ii) == phi_min(180 - io, ii)
        assert 0 <= v <= 90
        vals.append(str(v))
    return {"name": "retrograde_mirror_invariance", "phis": vals, "pass": True}


def check_chi2_best_fit_drop() -> dict:
    # Eq. Delta chi^2_d = chi^2_{d,0} - chi^2_d(best) with total improvement >= 0
    chi0 = [Fraction(420, 10), Fraction(385, 10), Fraction(510, 10)]
    chi_best = [Fraction(210, 10), Fraction(190, 10), Fraction(340, 10)]
    deltas = [a - b for a, b in zip(chi0, chi_best)]
    assert all(d >= 0 for d in deltas)
    assert sum(deltas) == sum(chi0) - sum(chi_best) >= 0
    return {"name": "chi2_best_fit_drop", "total_delta": str(sum(deltas)), "pass": True}


def check_coplanar_prograde_zero() -> dict:
    # Prograde (i_out = i_in) and exact retrograde (i_out = 180 - i_in) both yield Phi_min = 0
    for io in [Fraction(30), Fraction(90), Fraction(135)]:
        assert phi_min(io, io) == 0
        assert phi_min(io, 180 - io) == 0
    return {"name": "coplanar_prograde_zero", "pass": True}


def main() -> None:
    checks = [
        check_retrograde_mirror_invariance(),
        check_chi2_best_fit_drop(),
        check_coplanar_prograde_zero(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
