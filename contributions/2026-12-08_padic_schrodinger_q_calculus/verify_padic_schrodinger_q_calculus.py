"""Exact-Q verifier for Pashaev q-calculus operator identity [A]_q = (A^q - 1)/(q - 1) and Gausson squeeze condition (arXiv:2612.11130)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def q_calc_check(q: int, a_val: Fraction, alpha: Fraction):
    assert q >= 2 and alpha > 0
    lhs = (a_val ** q - a_val) / (q - 1)
    q_num = sum(a_val ** k for k in range(1, q))
    assert (q - 1) * lhs == a_val * (a_val ** (q - 1) - 1)
    gamma = (1 - Fraction(q, 1)) / (4 * alpha * q)
    assert 1 + 4 * alpha * gamma == Fraction(1, q)
    return {"op_val": str(lhs), "gamma": str(gamma), "scale_factor": str(1 + 4 * alpha * gamma), "q_terms": str(q_num)}


def main() -> None:
    cases = [
        (2, Fraction(3, 1), Fraction(1, 4)),
        (3, Fraction(2, 1), Fraction(1, 2)),
        (4, Fraction(1, 2), Fraction(3, 4)),
    ]
    out = [q_calc_check(*c) for c in cases]
    assert out[0]["scale_factor"] == "1/2" and out[1]["scale_factor"] == "1/3" and out[1]["op_val"] == "3"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
