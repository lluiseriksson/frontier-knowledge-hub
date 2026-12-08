"""Exact-Q verifier for TRT-LBM palindromic interface polynomial discriminant (1+st)^2 - (s+t)^2 = (1-s^2)(1-t^2) (arXiv:2612.11195)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def trt_check(s: Fraction, t: Fraction):
    disc_q = (1 + s * t) ** 2 - (s + t) ** 2
    factored = (1 - s * s) * (1 - t * t)
    assert disc_q == factored
    # Palindromic sum of roots mu1 + mu2 = 2(1 + s*t)/(s + t), product = 1
    assert (s + t) * (1 ** 2) - 2 * (1 + s * t) * 1 + (s + t) == 2 * (s + t - 1 - s * t)
    assert s + t - 1 - s * t == -(1 - s) * (1 - t)
    return {"s": str(s), "t": str(t), "disc_q": str(disc_q), "nonneg": (disc_q >= 0)}


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 3)),
        (Fraction(1, 1), Fraction(2, 5)),
        (Fraction(3, 5), Fraction(-4, 5)),
    ]
    out = [trt_check(*c) for c in cases]
    assert out[1]["disc_q"] == "0" and all(x["nonneg"] for x in out)
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
