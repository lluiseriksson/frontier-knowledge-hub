"""Zero-float exact-Q verifier for arXiv:2612.11289 (Schur Complement Coriolis)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def schur_energy(inertia: Fraction, coriolis: Fraction, g_int: Fraction, omega: Fraction, qdot: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    assert inertia > 0 and g_int > 0
    rho = coriolis / inertia
    s_eff = g_int - coriolis * coriolis / inertia
    assert s_eff > 0 and s_eff <= g_int
    t2_raw = inertia * omega * omega + 2 * omega * coriolis * qdot + g_int * qdot * qdot
    t2_comp = inertia * (omega + rho * qdot) ** 2 + s_eff * qdot * qdot
    assert t2_raw == t2_comp
    assert t2_comp >= 0
    return rho, s_eff, t2_comp


def main() -> None:
    cases = [
        (Fraction(4, 1), Fraction(2, 1), Fraction(3, 1), Fraction(1, 2), Fraction(3, 2)),
        (Fraction(5, 2), Fraction(-1, 1), Fraction(2, 1), Fraction(2, 1), Fraction(-1, 1)),
        (Fraction(3, 1), Fraction(0, 1), Fraction(4, 1), Fraction(1, 3), Fraction(1, 2)),
    ]
    digests = []
    for i_rot, c_cor, g_int, om, qd in cases:
        rho, s_eff, t2 = schur_energy(i_rot, c_cor, g_int, om, qd)
        digests.append({
            "s_eff": f"{s_eff.numerator}/{s_eff.denominator}",
            "t2": f"{t2.numerator}/{t2.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
