"""Exact-Q verifier for FuseBack gated frequency-semantic residual blend F_out = alpha F_fre + (1 - alpha) F_sem (arXiv:2612.11157)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def fuseback_check(alpha: Fraction, f_fre: Fraction, f_sem: Fraction):
    assert 0 <= alpha <= 1
    f_out = alpha * f_fre + (1 - alpha) * f_sem
    assert min(f_fre, f_sem) <= f_out <= max(f_fre, f_sem)
    assert f_out - f_sem == alpha * (f_fre - f_sem)
    dual_out = alpha * f_sem + (1 - alpha) * f_fre
    assert f_out + dual_out == f_fre + f_sem
    return {"f_out": str(f_out), "delta_sem": str(f_out - f_sem), "sum_dual": str(f_out + dual_out)}


def main() -> None:
    cases = [
        (Fraction(1, 4), Fraction(8, 1), Fraction(4, 1)),
        (Fraction(0, 1), Fraction(3, 2), Fraction(7, 2)),
        (Fraction(1, 1), Fraction(5, 3), Fraction(1, 3)),
    ]
    out = [fuseback_check(*c) for c in cases]
    assert out[0]["f_out"] == "5" and out[1]["delta_sem"] == "0" and out[2]["f_out"] == "5/3"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
