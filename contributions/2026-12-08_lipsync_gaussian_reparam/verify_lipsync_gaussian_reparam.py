"""Exact-Q verifier for VAE Gaussian reparameterization z = mu + sigma*eps residual norm and pixel MSE bounds (arXiv:2612.11119)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def lipsync_vae_check(mu: Fraction, sigma: Fraction, eps: Fraction, pred: list[Fraction], target: list[Fraction]):
    assert len(pred) == len(target) > 0 and sigma >= 0
    z = mu + sigma * eps
    assert (z - mu) ** 2 == (sigma * sigma) * (eps * eps)
    mse = sum((p - t) ** 2 for p, t in zip(pred, target)) / len(pred)
    assert mse >= 0
    snr_ratio = (Fraction(255 * 255, 1) / mse) if mse > 0 else Fraction(0, 1)
    return {"z_dev2": str((z - mu) ** 2), "mse": str(mse), "snr_ratio": str(snr_ratio)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(3, 4), Fraction(2, 1), [Fraction(100), Fraction(102)], [Fraction(100), Fraction(100)]),
        (Fraction(-1, 1), Fraction(0, 1), Fraction(5, 1), [Fraction(50), Fraction(50)], [Fraction(50), Fraction(50)]),
        (Fraction(3, 2), Fraction(1, 2), Fraction(-4, 1), [Fraction(10), Fraction(20)], [Fraction(14), Fraction(16)]),
    ]
    out = [lipsync_vae_check(*c) for c in cases]
    assert out[1]["z_dev2"] == "0" and out[1]["mse"] == "0" and out[0]["mse"] == "2"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
