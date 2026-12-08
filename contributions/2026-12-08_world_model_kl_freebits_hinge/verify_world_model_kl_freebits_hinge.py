"""Exact-Q verifier for world-model free-bits KL loss max(D_KL, kappa) and composite weighting (arXiv:2612.11204)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def wm_check(kl_dyn: Fraction, kl_rep: Fraction, kappa: Fraction, lam_a: Fraction, l_act: Fraction, lam_g: Fraction, l_grp: Fraction):
    l_dyn = max(kl_dyn, kappa)
    l_rep = max(kl_rep, kappa)
    assert l_dyn >= kappa and l_dyn >= kl_dyn
    assert l_rep >= kappa and l_rep >= kl_rep
    l_student = lam_a * l_act + lam_g * l_grp
    assert l_student >= lam_a * l_act and l_student >= lam_g * l_grp
    return {"l_dyn": str(l_dyn), "l_rep": str(l_rep), "l_student": str(l_student)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(5, 2), Fraction(1, 1), Fraction(1, 1), Fraction(3, 4), Fraction(1, 2), Fraction(2, 3)),
        (Fraction(0, 1), Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(1, 2), Fraction(0, 1), Fraction(5, 1)),
        (Fraction(7, 4), Fraction(3, 4), Fraction(3, 4), Fraction(1, 2), Fraction(0, 1), Fraction(1, 4), Fraction(0, 1)),
    ]
    out = [wm_check(*c) for c in cases]
    assert out[0]["l_dyn"] == "1" and out[1]["l_dyn"] == "1" and out[2]["l_student"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
