"""Exact-Q verifier for arXiv:2612.10944 (JAM latent Gaussian-to-isotropic & shape regularizer)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_jam_reg(mu: list[Fraction], sigma: list[Fraction], l_shape: Fraction) -> dict[str, str]:
    assert len(mu) == len(sigma) and len(mu) >= 2 and l_shape >= 0
    d = len(mu)
    mu_sq = sum(m * m for m in mu)
    sig_sq = sum((s - 1) * (s - 1) for s in sigma)
    v_reg = (mu_sq + sig_sq) / d + Fraction(3, 4) * l_shape
    assert v_reg >= Fraction(3, 4) * l_shape >= 0
    if all(m == 0 for m in mu) and all(s == 1 for s in sigma):
        assert v_reg == Fraction(3, 4) * l_shape
    return {"mu_sq": str(mu_sq), "sig_sq": str(sig_sq), "v_reg": str(v_reg)}


def main() -> None:
    cases = [
        ([Fraction(0, 1), Fraction(0, 1)], [Fraction(1, 1), Fraction(1, 1)], Fraction(4, 3)),
        ([Fraction(1, 2), Fraction(-1, 2)], [Fraction(3, 2), Fraction(1, 2)], Fraction(2, 1)),
        ([Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 1), Fraction(0, 1)], Fraction(0, 1)),
    ]
    out = [check_jam_reg(*c) for c in cases]
    assert out[0]["v_reg"] == "1" and out[1]["mu_sq"] == "1/2" and out[2]["sig_sq"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
