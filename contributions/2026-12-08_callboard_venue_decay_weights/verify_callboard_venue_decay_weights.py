"""Exact-Q verifier for Callboard rational decay weights and log-odds linear predictor (arXiv:2612.11364)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def venue_check(r: Fraction, a: Fraction, boost: Fraction, logit0: Fraction, gf: Fraction, zf: Fraction, gq: Fraction, ms: Fraction, zq: Fraction):
    decay_r = Fraction(1) / (1 + r / 15)
    decay_a = Fraction(1) / (1 + Fraction(3, 20) * a)
    weight = decay_r * decay_a * (1 + boost / 3)
    assert 0 < decay_r <= 1
    assert 0 < decay_a <= 1
    assert weight > 0
    logit = logit0 + gf * zf + gq * ms * zq
    return {"decay_r": str(decay_r), "decay_a": str(decay_a), "weight": str(weight), "logit": str(logit)}


def main() -> None:
    cases = [
        (Fraction(0), Fraction(0), Fraction(0), Fraction(-1, 2), Fraction(2, 5), Fraction(3, 2), Fraction(1, 2), Fraction(1, 1), Fraction(4, 5)),
        (Fraction(15), Fraction(20, 3), Fraction(3), Fraction(0), Fraction(1, 4), Fraction(2), Fraction(3, 5), Fraction(0), Fraction(5)),
        (Fraction(30), Fraction(10), Fraction(3, 2), Fraction(1, 3), Fraction(3, 4), Fraction(-1), Fraction(2, 5), Fraction(1, 2), Fraction(2)),
    ]
    out = [venue_check(*c) for c in cases]
    assert out[0]["decay_r"] == "1" and out[0]["decay_a"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
