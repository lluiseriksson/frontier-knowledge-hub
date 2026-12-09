"""Exact-Q verifier for arXiv:2612.10781 (Visuomotor Reweighting & Trap Probability)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10781"
TITLE = "The Illusion of Success: Why Valid Demonstrations Break Visuomotor Policies"


def check_effective_weight_amplification() -> dict:
    # Eq. (eq:weff): w_eff(alpha, gamma) = (alpha * gamma) / ((1 - alpha) + alpha * gamma)
    alpha = Fraction(1, 5)
    gamma = Fraction(4, 1)
    denom = (Fraction(1) - alpha) + alpha * gamma
    w_eff = (alpha * gamma) / denom
    surplus = (alpha * (Fraction(1) - alpha) * (gamma - Fraction(1))) / denom
    assert w_eff - alpha == surplus > 0
    assert Fraction(0) < alpha < w_eff < Fraction(1)
    return {"name": "effective_weight_amplification", "w_eff": str(w_eff), "surplus": str(surplus), "pass": True}


def check_local_trap_probability_bounds() -> dict:
    # Eq. (eq:ptrap): p_trap = rho * max(0, 1 - (H_exec - 1)/K) in [0, rho]
    rho = Fraction(3, 5)
    k = 8
    vals = []
    for h_exec in [1, 3, 9, 12]:
        pt = rho * max(Fraction(0), Fraction(1) - Fraction(h_exec - 1, k))
        assert Fraction(0) <= pt <= rho
        vals.append((h_exec, str(pt)))
    assert Fraction(3, 5) == rho * max(Fraction(0), Fraction(1) - Fraction(1 - 1, k))
    assert Fraction(0) == rho * max(Fraction(0), Fraction(1) - Fraction(9 - 1, k))
    return {"name": "local_trap_probability_bounds", "samples": vals, "pass": True}


def check_frustum_margin_visibility() -> dict:
    # Eq. (eq:qlocal): frustum margin [m, 1 - m] has positive width 1 - 2*m when 0 <= m < 1/2
    m = Fraction(1, 10)
    width = (Fraction(1) - m) - m
    assert width == Fraction(1) - 2 * m == Fraction(4, 5) > 0
    return {"name": "frustum_margin_visibility", "width": str(width), "pass": True}


def main() -> None:
    checks = [
        check_effective_weight_amplification(),
        check_local_trap_probability_bounds(),
        check_frustum_margin_visibility(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
