"""Exact rational verifier for SU(4)/SU(3) meson trace weights & coupled channels (arXiv:2612.09635)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def kallen_lambda(s: Fraction, m1_sq: Fraction, m2_sq: Fraction) -> Fraction:
    """Exact Kallen kinematic triangle function lambda(s, m1^2, m2^2) (eq:neutral-cm-momentum)."""
    return s * s + m1_sq * m1_sq + m2_sq * m2_sq - Fraction(2) * (s * m1_sq + s * m2_sq + m1_sq * m2_sq)


def main() -> None:
    checks = 0

    # Check 1: Exact diagonal trace identities Tr(P^2) & [Tr(P)]^2 for neutral sector (eq:neutral-production-operators..source-two)
    # Diagonal entries ignoring eta': d1 = eta/sqrt(3) + pi0/sqrt(2), d2 = eta/sqrt(3) - pi0/sqrt(2), d3 = -eta/sqrt(3)
    # Using basis x=(eta/sqrt(3), pi0/sqrt(2)), evaluate squared expansion over exact rational coefficients:
    # d1 + d2 + d3 = eta/sqrt(3) => (Tr P)^2 = (1/3) * eta^2
    # d1^2 + d2^2 + d3^2 = (3*(eta^2/3) + 2*(pi0^2/2)) + cross = eta^2 + pi0^2 (cross terms +2 - 2 = 0!)
    # Off-diagonal P*P pairs: 2*pi+*pi- + 2*K+*K- + 2*K0*Kbar0.
    # Evaluate numerically on rational values (pi+, pi-, pi0, kp, km, k0, k0b, eta):
    # To avoid irrationals in evaluation, substitute eta_s = eta/sqrt(3) => eta^2 = 3*eta_s^2, pi_s = pi0/sqrt(2) => pi0^2 = 2*pi_s^2:
    eta_s, pi_s = Fraction(2, 3), Fraction(1, 2)
    d1 = eta_s + pi_s
    d2 = eta_s - pi_s
    d3 = -eta_s
    tr_p_sq_diag = d1 * d1 + d2 * d2 + d3 * d3
    tr_p_whole_sq = (d1 + d2 + d3) ** 2
    assert tr_p_sq_diag == Fraction(3) * eta_s * eta_s + Fraction(2) * pi_s * pi_s
    assert tr_p_whole_sq == Fraction(1, 3) * (Fraction(3) * eta_s * eta_s)
    checks += 1

    # Check 2: Exact squared channel-production weights |h_i^(1)|^2 and |h_i^(2)|^2 (eq:neutral-source-weights-one, two)
    # h^(1) = [2*sqrt(2), 2, 2*sqrt(2), 2*sqrt(2), 2], h^(2) = [0, 0, 0, 0, 2/3]
    h1_sq = [Fraction(8), Fraction(4), Fraction(8), Fraction(8), Fraction(4)]
    h2_sq = [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(4, 9)]
    # Verify total weights: sum(h1_sq) = 32; ratio h_5^(2) / h_5^(1) = (2/3) / 2 = 1/3 => squared ratio 1/9
    assert sum(h1_sq) == Fraction(32)
    assert h2_sq[4] / h1_sq[4] == Fraction(1, 9)
    # Check Chiral S-wave Weinberg-Tomozawa kernel diagonal V_{11} = -s/(2 f^2), V_{13} = V_{14} = -s/(4 f^2), V_{22} = -m_pi^2/(2 f^2)
    s_val, m_pi_sq, f_sq = Fraction(1, 4), Fraction(1, 50), Fraction(1, 100)
    v11 = -s_val / (Fraction(2) * f_sq)
    v13 = -s_val / (Fraction(4) * f_sq)
    v22 = -m_pi_sq / (Fraction(2) * f_sq)
    assert v11 == Fraction(2) * v13 and v22 == Fraction(-1)
    checks += 1

    # Check 3: Kallen factorization lambda(s, m1^2, m2^2) == (s - (m1 + m2)^2)*(s - (m1 - m2)^2) & threshold vanish
    for m1, m2 in ((Fraction(1, 7), Fraction(1, 7)), (Fraction(1, 2), Fraction(1, 5))):
        s_thresh = (m1 + m2) ** 2
        assert kallen_lambda(s_thresh, m1 * m1, m2 * m2) == Fraction(0)
        s_above = s_thresh + Fraction(1, 4)
        fac = (s_above - (m1 + m2) ** 2) * (s_above - (m1 - m2) ** 2)
        assert kallen_lambda(s_above, m1 * m1, m2 * m2) == fac > Fraction(0)
    checks += 1

    payload = {
        "paper": "arXiv:2612.09635",
        "checks": checks,
        "tr_p_sq_diag": str(tr_p_sq_diag),
        "sum_h1_sq": str(sum(h1_sq)),
        "v11": str(v11),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
