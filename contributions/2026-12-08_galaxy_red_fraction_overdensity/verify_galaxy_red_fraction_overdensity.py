"""Exact-Q verifier for completeness-weighted galaxy red fraction [0, 1] and overdensity >= -1 (arXiv:2612.11239)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def galaxy_check(w_vmax: list[Fraction], w_spec: list[Fraction], red_flags: list[int], sigma_g: Fraction, sigma_mean: Fraction):
    weights = [a * b for a, b in zip(w_vmax, w_spec)]
    w_tot = sum(weights)
    w_red = sum(w * r for w, r in zip(weights, red_flags))
    f_red = w_red / w_tot
    delta = (sigma_g - sigma_mean) / sigma_mean
    assert 0 <= f_red <= 1
    assert delta >= -1
    assert delta + 1 == sigma_g / sigma_mean
    return {"f_red": str(f_red), "delta": str(delta), "w_tot": str(w_tot)}


def main() -> None:
    cases = [
        ([Fraction(3, 2), Fraction(2, 1), Fraction(1, 1)], [Fraction(4, 5), Fraction(1, 1), Fraction(1, 2)], [1, 0, 1], Fraction(12), Fraction(5)),
        ([Fraction(1), Fraction(2)], [Fraction(1), Fraction(1)], [1, 1], Fraction(0), Fraction(4)),
        ([Fraction(5, 4), Fraction(3, 4)], [Fraction(2, 3), Fraction(1, 3)], [0, 0], Fraction(5), Fraction(5)),
    ]
    out = [galaxy_check(*c) for c in cases]
    assert out[1]["f_red"] == "1" and out[1]["delta"] == "-1"
    assert out[2]["f_red"] == "0" and out[2]["delta"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
