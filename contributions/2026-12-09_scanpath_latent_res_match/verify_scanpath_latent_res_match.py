"""Exact-Q verifier for arXiv:2612.11060 (latent feature residual matching & contraction)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_latent_match(f_tilde: Fraction, f_target: Fraction, gamma: Fraction) -> dict[str, str]:
    d = f_tilde - f_target
    f_hat = f_tilde + gamma * d
    err_after = f_hat - f_target
    assert err_after == (1 + gamma) * d
    err_sq_before = d * d
    err_sq_after = err_after * err_after
    if Fraction(-2, 1) < gamma < Fraction(0, 1) and d != 0:
        assert err_sq_after < err_sq_before
    return {"d": str(d), "f_hat": str(f_hat), "ratio": str(1 + gamma)}


def main() -> None:
    cases = [
        (Fraction(5, 2), Fraction(1, 2), Fraction(-1, 2)),
        (Fraction(3, 1), Fraction(1, 1), Fraction(-1, 1)),
        (Fraction(1, 4), Fraction(3, 4), Fraction(-3, 4)),
    ]
    out = [check_latent_match(*c) for c in cases]
    assert out[0]["f_hat"] == "3/2" and out[1]["f_hat"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
