"""Exact-Q verifier for arXiv:2612.10959 (3DE-Agent OPSD self-distillation & triangle bound)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_opsd(f_s: list[Fraction], f_t: list[Fraction], f_gt: list[Fraction], sig_t: Fraction) -> dict[str, str]:
    assert len(f_s) == len(f_t) == len(f_gt) and sig_t > 0
    inv_var = Fraction(1, 1) / (sig_t * sig_t)
    opsd = inv_var * sum((fs - ft) ** 2 for fs, ft in zip(f_s, f_t))
    tgt_err = inv_var * sum((fs - fg) ** 2 for fs, fg in zip(f_s, f_gt))
    tea_err = inv_var * sum((ft - fg) ** 2 for ft, fg in zip(f_t, f_gt))
    # Quadratic triangle inequality: ||f_S - f_gt||^2 <= 2*(||f_S - f_T||^2 + ||f_T - f_gt||^2)
    assert tgt_err <= 2 * (opsd + tea_err)
    assert opsd >= 0
    if f_s == f_t:
        assert opsd == 0
    return {"opsd": str(opsd), "tgt_err": str(tgt_err), "bound": str(2 * (opsd + tea_err))}


def main() -> None:
    cases = [
        ([Fraction(1, 2), Fraction(3, 4)], [Fraction(1, 2), Fraction(3, 4)], [Fraction(0, 1), Fraction(1, 2)], Fraction(1, 2)),
        ([Fraction(1, 1), Fraction(2, 3)], [Fraction(1, 2), Fraction(1, 3)], [Fraction(0, 1), Fraction(1, 2)], Fraction(1, 1)),
        ([Fraction(-1, 3), Fraction(2, 5)], [Fraction(1, 3), Fraction(-1, 5)], [Fraction(1, 5), Fraction(1, 5)], Fraction(2, 1)),
    ]
    out = [check_opsd(*c) for c in cases]
    assert out[0]["opsd"] == "0" and out[1]["opsd"] == "13/36"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
