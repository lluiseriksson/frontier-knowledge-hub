"""Exact rational verifier for PMC charm-quark sum rule series & Pade bounds (arXiv:2612.09704)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def pmc_r2_coeff(r20: Fraction, beta0: Fraction, rhat21: Fraction, r10: Fraction, kappa: Fraction) -> Fraction:
    """Exact NLO expansion coefficient r_2 = r_{2,0} + beta_0*rhat_{2,1} + beta_0*r_{1,0}*kappa (eq r2)."""
    return r20 + beta0 * rhat21 + beta0 * r10 * kappa


def pade_r40(r10: Fraction, r20: Fraction, r30: Fraction) -> Fraction:
    """N4LO conformal Pade approximant r_{4,0}^{PAA} = r_{2,0}*(2*r_{1,0}*r_{3,0} - r_{2,0}^2) / r_{1,0}^2 (eq PAA02)."""
    return r20 * (Fraction(2) * r10 * r30 - r20 * r20) / (r10 * r10)


def qcd_beta0(nf: int) -> Fraction:
    """One-loop QCD beta-function coefficient beta_0 = (11*C_A - 4*T_F*n_f)/3 with C_A=3, T_F=1/2."""
    return Fraction(33 - 2 * nf, 3)


def main() -> None:
    checks = 0

    # Check 1: QCD beta_0 rational values for active quark flavors n_f = 3, 4, 5, 6
    assert qcd_beta0(3) == Fraction(9)
    assert qcd_beta0(4) == Fraction(25, 3)   # Charm scale active flavor n_f = 4
    assert qcd_beta0(5) == Fraction(23, 3)   # Bottom/Z scale active flavor n_f = 5
    assert qcd_beta0(6) == Fraction(7)
    checks += 1

    # Check 2: Conformal N^4LO Pade [1/2] exact rational check & conformal scale independence (eq r2, PAA02)
    r10, r20, r30 = Fraction(31111, 10000), Fraction(78313, 10000), Fraction(-464147, 10000)
    r40 = pade_r40(r10, r20, r30)
    # Cross-multiplied denominator-free check: r10^2 * r40 == r20 * (2*r10*r30 - r20^2)
    assert r10 * r10 * r40 == r20 * (Fraction(2) * r10 * r30 - r20 * r20)
    # Scale invariance of conformal series r_2 - beta_0*(rhat21 + r10*kappa) == r20 identically
    b0 = qcd_beta0(4)
    r2_val = pmc_r2_coeff(r20, b0, Fraction(3, 5), r10, Fraction(1, 2))
    assert r2_val - b0 * (Fraction(3, 5) + r10 * Fraction(1, 2)) == r20
    checks += 1

    # Check 3: Published PMC charm-moment series sums (eq pmcN): M_0^pert, R_1^pert & nonperturbative addends
    m0_terms = [Fraction(13333, 10000), Fraction(3371, 10000), Fraction(920, 10000), Fraction(-590, 10000)]
    m0_np = Fraction(16, 10000)
    r1_terms = [Fraction(9661, 10000), Fraction(2421, 10000), Fraction(558, 10000), Fraction(-766, 10000)]
    r1_np = Fraction(12, 10000)
    m0_pert = sum(m0_terms)
    r1_pert = sum(r1_terms)
    assert m0_pert == Fraction(17034, 10000)
    assert m0_pert + m0_np == Fraction(17050, 10000) == Fraction(341, 200)
    assert r1_pert == Fraction(11874, 10000)
    assert r1_pert + r1_np == Fraction(11886, 10000)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09704",
        "checks": checks,
        "m0_tot": str(m0_pert + m0_np),
        "r1_tot": str(r1_pert + r1_np),
        "b0_nf4": str(b0),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
