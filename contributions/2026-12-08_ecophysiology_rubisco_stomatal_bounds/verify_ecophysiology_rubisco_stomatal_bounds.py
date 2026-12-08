"""Zero-float exact-Q verifier for arXiv:2612.11342 (Stomatal & Rubisco Scaling)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def rubisco_an(vcmax: Fraction, ci: Fraction, gamma_star: Fraction, k_c: Fraction, r_d: Fraction) -> Fraction:
    assert vcmax >= 0 and ci > 0 and gamma_star > 0 and k_c > 0 and r_d >= 0
    return vcmax * (ci - gamma_star) / (ci + k_c) - r_d


def medlyn_gs(g0: Fraction, g1: Fraction, inv_sqrt_vpd: Fraction, a_n: Fraction, c_s: Fraction) -> Fraction:
    assert g0 >= 0 and g1 >= 0 and inv_sqrt_vpd >= 0 and c_s > 0
    return g0 + Fraction(8, 5) * (Fraction(1) + g1 * inv_sqrt_vpd) * a_n / c_s


def main() -> None:
    cases = [
        (Fraction(60), Fraction(280), Fraction(40), Fraction(260), Fraction(1), Fraction(1, 100), Fraction(4), Fraction(1), Fraction(400), Fraction(3, 1)),
        (Fraction(80), Fraction(40), Fraction(40), Fraction(260), Fraction(2), Fraction(1, 50), Fraction(3), Fraction(2), Fraction(420), Fraction(2, 1)),
        (Fraction(50), Fraction(350), Fraction(40), Fraction(250), Fraction(3, 2), Fraction(0), Fraction(5), Fraction(1, 2), Fraction(400), Fraction(4, 1)),
    ]
    digests = []
    for vc, ci, gs, kc, rd, g0, g1, isv, cs, lai in cases:
        an = rubisco_an(vc, ci, gs, kc, rd)
        assert an < vc - rd
        assert rubisco_an(vc, gs, gs, kc, rd) == -rd
        gs_val = medlyn_gs(g0, g1, isv, max(an, Fraction(0)), cs)
        assert gs_val >= g0
        vc_eco = lai * vc
        assert vc_eco >= 0
        digests.append({
            "an": f"{an.numerator}/{an.denominator}",
            "gs": f"{gs_val.numerator}/{gs_val.denominator}",
            "vc_eco": f"{vc_eco.numerator}/{vc_eco.denominator}",
        })

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
