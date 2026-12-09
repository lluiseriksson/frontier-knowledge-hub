"""Exact-Q verifier for arXiv:2612.11057 (MBE^2 <= RMSE^2 bias-variance error split & alpha-bar noise)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_cloud_retrieval(errs: list[Fraction], alpha_bar: Fraction) -> dict[str, str]:
    n = len(errs)
    assert n >= 2 and Fraction(0, 1) <= alpha_bar <= Fraction(1, 1)
    mbe = sum(errs) / n
    mse = sum(e * e for e in errs) / n
    var_diff = mse - mbe * mbe
    pair_var = sum((errs[i] - errs[j]) ** 2 for i in range(n) for j in range(i + 1, n)) / (n * n)
    assert var_diff == pair_var and var_diff >= 0
    assert mbe * mbe <= mse
    mae = sum(abs(e) for e in errs) / n
    assert mae * mae <= mse
    return {
        "mbe": str(mbe),
        "mse": str(mse),
        "var_diff": str(var_diff),
        "noise_w": str(1 - alpha_bar),
    }


def main() -> None:
    cases = [
        ([Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)], Fraction(3, 4)),
        ([Fraction(-1, 1), Fraction(1, 1), Fraction(0, 1)], Fraction(1, 2)),
        ([Fraction(2, 3), Fraction(2, 3), Fraction(2, 3)], Fraction(1, 5)),
    ]
    out = [check_cloud_retrieval(*c) for c in cases]
    assert out[0]["mbe"] == "3/2" and out[0]["var_diff"] == "2/3"
    assert out[1]["mbe"] == "0" and out[2]["var_diff"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
