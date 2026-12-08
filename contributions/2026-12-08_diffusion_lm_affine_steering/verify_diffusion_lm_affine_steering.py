"""Exact-Q verifier for diffusion LM affine gating rule h_tilde = h + alpha*d, alpha = c^T h + b, and L2 penalty gamma * alpha^2 (arXiv:2612.11158)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dlm_steer_check(h: list[Fraction], c_vec: list[Fraction], bias: Fraction, d_vec: list[Fraction], gamma: Fraction):
    assert gamma >= 0 and len(h) == len(c_vec) == len(d_vec)
    alpha = sum(ci * hi for ci, hi in zip(c_vec, h)) + bias
    h_tilde = [hi + alpha * di for hi, di in zip(h, d_vec)]
    shift2 = sum((ht - hi) ** 2 for ht, hi in zip(h_tilde, h))
    d2 = sum(di * di for di in d_vec)
    assert shift2 == (alpha * alpha) * d2
    pen = gamma * (alpha * alpha)
    assert pen >= 0
    return {"alpha": str(alpha), "shift2": str(shift2), "pen": str(pen)}


def main() -> None:
    cases = [
        ([Fraction(1), Fraction(2)], [Fraction(3), Fraction(-1)], Fraction(1, 2), [Fraction(2), Fraction(1)], Fraction(1, 4)),
        ([Fraction(2), Fraction(4)], [Fraction(1), Fraction(-1, 2)], Fraction(0, 1), [Fraction(3), Fraction(4)], Fraction(2, 1)),
        ([Fraction(-1), Fraction(0)], [Fraction(2), Fraction(5)], Fraction(2, 1), [Fraction(1), Fraction(-2)], Fraction(0, 1)),
    ]
    out = [dlm_steer_check(*c) for c in cases]
    assert out[1]["shift2"] == "0" and out[2]["pen"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
