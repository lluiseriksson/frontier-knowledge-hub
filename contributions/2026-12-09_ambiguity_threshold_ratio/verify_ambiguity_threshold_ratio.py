"""Exact-Q verifier for arXiv:2612.10970 (ambiguity aversion treatment threshold ratio)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_ambiguity_threshold(v_minus: Fraction, phi_uc: Fraction, v_plus: Fraction, k_conc: Fraction) -> dict[str, str]:
    # Under nondegeneracy: V^- < phi(u(c)) <= V^+
    assert v_minus < phi_uc <= v_plus
    assert k_conc > 0
    num = phi_uc - v_minus
    den = v_plus - v_minus
    mu_bar = num / den
    assert Fraction(0, 1) < mu_bar <= Fraction(1, 1)
    assert (1 - mu_bar) == (v_plus - phi_uc) / den >= 0
    # Affine invariance of threshold under scale k_conc and shift
    mu_scaled = (k_conc * phi_uc - k_conc * v_minus) / (k_conc * v_plus - k_conc * v_minus)
    assert mu_scaled == mu_bar
    return {"mu_bar": str(mu_bar), "one_m_mu": str(1 - mu_bar), "den": str(den)}


def main() -> None:
    cases = [
        (Fraction(1, 5), Fraction(2, 5), Fraction(7, 10), Fraction(3, 1)),
        (Fraction(-1, 2), Fraction(0, 1), Fraction(1, 2), Fraction(2, 1)),
        (Fraction(1, 4), Fraction(3, 4), Fraction(3, 4), Fraction(5, 2)),
    ]
    out = [check_ambiguity_threshold(*c) for c in cases]
    assert out[0]["mu_bar"] == "2/5" and out[1]["mu_bar"] == "1/2" and out[2]["mu_bar"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
