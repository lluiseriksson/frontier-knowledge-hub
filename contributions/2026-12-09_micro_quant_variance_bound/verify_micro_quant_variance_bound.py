"""Exact-Q verifier for arXiv:2612.10988 (MCU graphics quantization variance 1/12 & blend weights)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_mcu_quant(abs_w: list[Fraction], a: Fraction, b: Fraction) -> dict[str, str]:
    assert len(abs_w) >= 2 and all(w >= 0 for w in abs_w) and sum(abs_w) > 0
    assert a == 0 and b == 1
    # Exact polynomial antiderivative F(x) = x^3/3 - x^2/2 + x/4 for (x - 1/2)^2 on [0, 1]
    var_e = (b ** 3 - a ** 3) / 3 - (b ** 2 - a ** 2) / 2 + (b - a) / 4
    assert var_e == Fraction(1, 12)
    # Alpha-blending weights alpha_k = |w_k| / sum_{j<=k} |w_j|
    alphas = []
    running = Fraction(0, 1)
    for w in abs_w:
        running += w
        if running > 0:
            ak = w / running
            assert Fraction(0, 1) <= ak <= Fraction(1, 1)
            alphas.append(ak)
    return {"var_e": str(var_e), "last_alpha": str(alphas[-1]), "w_sum": str(running)}


def main() -> None:
    cases = [
        ([Fraction(1, 2), Fraction(3, 2), Fraction(2, 1)], Fraction(0, 1), Fraction(1, 1)),
        ([Fraction(3, 4), Fraction(1, 4), Fraction(1, 2)], Fraction(0, 1), Fraction(1, 1)),
        ([Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)], Fraction(0, 1), Fraction(1, 1)),
    ]
    out = [check_mcu_quant(*c) for c in cases]
    assert out[0]["var_e"] == "1/12" and out[0]["last_alpha"] == "1/2"
    assert out[2]["last_alpha"] == "1/4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
