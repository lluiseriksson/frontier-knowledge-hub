"""Exact-Q verifier for arXiv:2612.10765 (Neutrino Wave-Packet Renyi-2 Purity Plateau)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10765"
TITLE = "Angle-locked Rényi entropy plateau in wave-packet decoherence of neutrino oscillations: a population-preserving diagnostic"


def check_two_state_purity_enclosure() -> dict:
    # Eq. H_2(rho) = -ln Tr(rho^2) with Tr(rho) = p1 + p2 = 1, rho = [[p1, c], [c, p2]]
    # Tr(rho^2) = p1^2 + p2^2 + 2*c^2 satisfies 1/2 <= Tr(rho^2) <= 1 whenever c^2 <= p1*p2
    cases = [
        (Fraction(1, 2), Fraction(1, 2), Fraction(0)),     # maximally mixed: purity = 1/2
        (Fraction(1, 3), Fraction(2, 3), Fraction(1, 4)),  # intermediate coherence
        (Fraction(4, 13), Fraction(9, 13), Fraction(6, 13)),  # pure state c^2 = p1*p2: purity = 1
    ]
    purities = []
    for p1, p2, c in cases:
        assert p1 + p2 == Fraction(1) and c * c <= p1 * p2
        pur = p1 * p1 + p2 * p2 + 2 * c * c
        assert Fraction(1, 2) <= pur <= Fraction(1)
        assert 2 * pur - Fraction(1) == (p1 - p2) ** 2 + 4 * c * c >= 0
        purities.append(str(pur))
    assert Fraction(purities[0]) == Fraction(1, 2) and Fraction(purities[2]) == Fraction(1)
    return {"name": "two_state_purity_enclosure", "purities": purities, "pass": True}


def check_population_preserving_decoherence_monotonicity() -> dict:
    # Decoherence dampens off-diagonal |c| while fixing populations (p1, p2): purity decays monotonically
    p1, p2 = Fraction(2, 5), Fraction(3, 5)
    coherences = [Fraction(2, 5), Fraction(1, 4), Fraction(1, 10), Fraction(0)]
    purs = [p1 * p1 + p2 * p2 + 2 * c * c for c in coherences]
    for i in range(len(purs) - 1):
        assert purs[i] >= purs[i + 1]
    assert purs[-1] == p1 * p1 + p2 * p2 >= Fraction(1, 2)
    return {"name": "population_preserving_decoherence_monotonicity", "purities": [str(x) for x in purs], "pass": True}


def check_angle_locked_plateau_level() -> dict:
    # Diagonal asymptotic purity plateau depends solely on PMNS mixing populations sum_i p_i^2
    # Equal mixing p1 = p2 = 1/2 reaches minimum purity 1/2 (H_2 = ln 2)
    # Asymmetric mixing p1 = 3/4, p2 = 1/4 plateaus strictly above 1/2 at 10/16 = 5/8
    p_sym = Fraction(1, 2) ** 2 + Fraction(1, 2) ** 2
    p_asym = Fraction(3, 4) ** 2 + Fraction(1, 4) ** 2
    assert p_sym == Fraction(1, 2) < p_asym == Fraction(5, 8)
    return {"name": "angle_locked_plateau_level", "p_sym": str(p_sym), "p_asym": str(p_asym), "pass": True}


def main() -> None:
    checks = [
        check_two_state_purity_enclosure(),
        check_population_preserving_decoherence_monotonicity(),
        check_angle_locked_plateau_level(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
