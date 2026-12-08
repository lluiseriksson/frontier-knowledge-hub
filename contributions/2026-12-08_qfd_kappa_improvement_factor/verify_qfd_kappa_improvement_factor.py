"""Exact-Q verifier for Q-Filtered Decoding per-state factor kappa_S(u,v) = (1-u)/(V(1-u) + (1-V)(1-v)) (arXiv:2612.11172)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def qfd_kappa_check(v_prob: Fraction, u: Fraction, v: Fraction):
    assert 0 < v_prob < 1 and 0 <= u < 1 and 0 <= v <= 1
    denom = v_prob * (1 - u) + (1 - v_prob) * (1 - v)
    assert denom > 0
    kappa = (1 - u) / denom
    gap = (1 - u) - denom
    assert gap == (1 - v_prob) * (v - u)
    if u <= v:
        assert kappa >= 1
    else:
        assert kappa < 1
    return {"denom": str(denom), "kappa": str(kappa), "gap": str(gap)}


def main() -> None:
    cases = [
        (Fraction(1, 4), Fraction(1, 5), Fraction(3, 5)),
        (Fraction(1, 2), Fraction(2, 5), Fraction(2, 5)),
        (Fraction(2, 3), Fraction(4, 5), Fraction(1, 5)),
    ]
    out = [qfd_kappa_check(*c) for c in cases]
    assert out[0]["kappa"] == "8/5" and out[1]["kappa"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
