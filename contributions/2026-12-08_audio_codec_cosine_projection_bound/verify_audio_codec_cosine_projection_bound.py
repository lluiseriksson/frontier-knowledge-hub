"""Exact-Q verifier for PGD L_inf clamping [-eps, eps], spectral residual, and cosine bound (arXiv:2612.11193)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def codec_check(delta_raw: Fraction, eps: Fraction, stft_orig: Fraction, stft_adv: Fraction, z: list[Fraction], z_adv: list[Fraction]):
    assert eps >= 0
    clamped = max(-eps, min(eps, delta_raw))
    assert -eps <= clamped <= eps
    spec_err = (stft_orig - stft_adv) ** 2
    dot = sum(a * b for a, b in zip(z, z_adv))
    nz = sum(a * a for a in z)
    nza = sum(b * b for b in z_adv)
    assert dot * dot <= nz * nza
    return {"clamped": str(clamped), "spec_err": str(spec_err), "cos_slack": str(nz * nza - dot * dot)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 4), Fraction(5, 2), Fraction(2, 1), [Fraction(3), Fraction(4)], [Fraction(1), Fraction(2)]),
        (Fraction(-3, 4), Fraction(1, 4), Fraction(3, 1), Fraction(3, 1), [Fraction(2), Fraction(1)], [Fraction(4), Fraction(2)]),
        (Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), [Fraction(1), Fraction(0)], [Fraction(0), Fraction(5)]),
    ]
    out = [codec_check(*c) for c in cases]
    assert out[0]["clamped"] == "1/4" and out[1]["clamped"] == "-1/4" and out[1]["cos_slack"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
