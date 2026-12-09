"""Exact-Q verifier for arXiv:2612.10998 (MSESpace CSEP AM-GM & PSQ midpoint)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_msespace(gam: Fraction, c: Fraction, m_scores: list[Fraction], a_scores: list[Fraction]) -> dict[str, str]:
    assert gam >= 0 and c >= 0 and len(m_scores) == len(a_scores) and len(m_scores) >= 2
    # CSEP^2 = gamma * c satisfies 4*gamma*c <= (gamma + c)^2 with gap (gamma - c)^2
    csep_sq = gam * c
    am_sq = ((gam + c) ** 2) / 4
    gap = ((gam - c) ** 2) / 4
    assert am_sq - csep_sq == gap and gap >= 0 and csep_sq <= am_sq
    psq_terms = [(m + a) / 2 for m, a in zip(m_scores, a_scores)]
    psq = sum(psq_terms) / len(psq_terms)
    assert min(psq_terms) <= psq <= max(psq_terms)
    return {"csep_sq": str(csep_sq), "gap": str(gap), "psq": str(psq)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 2), [Fraction(3, 4), Fraction(4, 5)], [Fraction(1, 2), Fraction(3, 5)]),
        (Fraction(1, 4), Fraction(1, 1), [Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)], [Fraction(3, 5), Fraction(2, 5), Fraction(4, 5)]),
        (Fraction(9, 10), Fraction(2, 5), [Fraction(1, 1), Fraction(3, 4)], [Fraction(3, 4), Fraction(1, 2)]),
    ]
    out = [check_msespace(*c) for c in cases]
    assert out[0]["gap"] == "0" and out[1]["csep_sq"] == "1/4" and out[1]["gap"] == "9/64"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
