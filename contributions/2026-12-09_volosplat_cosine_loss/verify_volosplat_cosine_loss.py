"""Exact-Q verifier for arXiv:2612.10951 (VoLoDSplat cosine similarity & RGB-LPIPS loss)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_volosplat(f1: list[Fraction], f2: list[Fraction], lam1: Fraction, lam2: Fraction, mse: Fraction, lpips: Fraction) -> dict[str, str]:
    assert sum(x * x for x in f1) == 1 and sum(x * x for x in f2) == 1
    assert lam1 >= 0 and lam2 >= 0 and mse >= 0 and lpips >= 0
    cos_sim = sum(a * b for a, b in zip(f1, f2))
    assert Fraction(-1, 1) <= cos_sim <= Fraction(1, 1)
    rgb_loss = lam1 * mse + lam2 * lpips
    assert rgb_loss >= lam1 * mse >= 0 and rgb_loss >= lam2 * lpips >= 0
    return {"cos_sim": str(cos_sim), "rgb_loss": str(rgb_loss), "diff": str(1 - cos_sim)}


def main() -> None:
    cases = [
        ([Fraction(3, 5), Fraction(4, 5)], [Fraction(4, 5), Fraction(3, 5)], Fraction(4, 5), Fraction(1, 5), Fraction(1, 2), Fraction(1, 4)),
        ([Fraction(1, 1), Fraction(0, 1)], [Fraction(-1, 1), Fraction(0, 1)], Fraction(1, 1), Fraction(1, 2), Fraction(0, 1), Fraction(2, 3)),
        ([Fraction(5, 13), Fraction(12, 13)], [Fraction(5, 13), Fraction(12, 13)], Fraction(3, 2), Fraction(1, 4), Fraction(2, 5), Fraction(4, 5)),
    ]
    out = [check_volosplat(*c) for c in cases]
    assert out[0]["cos_sim"] == "24/25" and out[1]["cos_sim"] == "-1" and out[2]["cos_sim"] == "1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
