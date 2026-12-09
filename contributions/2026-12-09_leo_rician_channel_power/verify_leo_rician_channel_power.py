"""Exact-Q verifier for arXiv:2612.11023 (LEO satellite Rician LoS/NLoS power conservation)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_rician_power(kappa: Fraction, gamma: Fraction) -> dict[str, str]:
    assert kappa >= 0 and gamma >= 0
    # Per-real/imag variance: alpha_bar^2 = kappa * gamma / (2*(1 + kappa)), beta = gamma / (2*(1 + kappa))
    denom = 2 * (1 + kappa)
    alpha_sq = (kappa * gamma) / denom
    beta = gamma / denom
    total = 2 * (alpha_sq + beta)
    assert total == gamma
    assert alpha_sq == kappa * beta
    if kappa >= 1:
        assert alpha_sq >= beta
    else:
        assert alpha_sq <= beta
    return {"alpha_sq": str(alpha_sq), "beta": str(beta), "total": str(total)}


def main() -> None:
    cases = [
        (Fraction(0, 1), Fraction(4, 5)),
        (Fraction(1, 1), Fraction(2, 3)),
        (Fraction(9, 1), Fraction(5, 2)),
    ]
    out = [check_rician_power(*c) for c in cases]
    assert out[0]["alpha_sq"] == "0" and out[0]["beta"] == "2/5"
    assert out[1]["alpha_sq"] == out[1]["beta"]
    assert out[2]["alpha_sq"] == "9/8" and out[2]["beta"] == "1/8"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
