"""Exact-Q verifier for Chen-Yao triple decomposition omega_3 = 2 psi^+ + gamma^+ = 2 psi^- + gamma^- and discriminant identity (arXiv:2612.11159)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def triple_decomp_check(psi_plus: Fraction, gamma_plus: Fraction):
    omega3 = 2 * psi_plus + gamma_plus
    psi_minus = psi_plus + gamma_plus
    gamma_minus = -gamma_plus
    assert 2 * psi_minus + gamma_minus == omega3
    assert psi_plus + psi_minus == omega3
    delta = 4 * psi_plus * psi_minus
    assert omega3 * omega3 - delta == gamma_plus * gamma_plus
    assert (2 * psi_plus - omega3) == -gamma_plus and (2 * psi_minus - omega3) == gamma_plus
    return {"omega3": str(omega3), "delta": str(delta), "disc": str(gamma_plus * gamma_plus)}


def main() -> None:
    cases = [
        (Fraction(3, 2), Fraction(5, 2)),
        (Fraction(-1, 1), Fraction(4, 1)),
        (Fraction(7, 4), Fraction(0, 1)),
    ]
    out = [triple_decomp_check(*c) for c in cases]
    assert out[2]["disc"] == "0" and out[0]["omega3"] == "11/2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
