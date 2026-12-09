"""Exact-Q verifier for arXiv:2612.11008 (anytime martingale confidence width decay)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_conf_width(n_start: int, rho: Fraction, delta: Fraction, sigma: Fraction) -> dict[str, str]:
    assert n_start >= 1 and rho >= 0 and Fraction(0, 1) < delta <= Fraction(1, 1) and sigma > 0
    vals = []
    for n in range(n_start, n_start + 4):
        rad_sq = (sigma * sigma * (n + rho)) / (n * n)
        if rho > 0:
            assert (n + rho) / (rho * delta * delta) > 1
        vals.append(rad_sq)
    for k in range(len(vals) - 1):
        assert vals[k + 1] < vals[k]
    return {"w2_start": str(vals[0]), "w2_end": str(vals[-1]), "ratio": str(vals[-1] / vals[0])}


def main() -> None:
    cases = [
        (1, Fraction(1, 1), Fraction(1, 2), Fraction(1, 1)),
        (3, Fraction(2, 1), Fraction(1, 4), Fraction(3, 2)),
        (5, Fraction(1, 2), Fraction(1, 10), Fraction(2, 1)),
    ]
    out = [check_conf_width(*c) for c in cases]
    assert out[0]["w2_start"] == "2" and out[0]["w2_end"] == "5/16"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
