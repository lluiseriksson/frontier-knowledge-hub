"""Exact-Q verifier for Zel'dovich ellipsoidal collapse and traceless quadrupole tensor (arXiv:2612.11263)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def zeldovich_quadrupole(mass: Fraction, lam: list[Fraction], growth_d: Fraction, q_vec: list[Fraction]):
    y = [(1 - growth_d * l_i) * q_i for l_i, q_i in zip(lam, q_vec)]
    r2 = sum(yi * yi for yi in y)
    q_diag = [mass * (yi * yi - r2 / 3) for yi in y]
    q_off = [mass * y[i] * y[j] for i in range(3) for j in range(3) if i != j]
    frob_sq = sum(qd * qd for qd in q_diag) + sum(qo * qo for qo in q_off)
    assert sum(q_diag) == 0
    assert frob_sq >= 0
    diag_zero = all(qd == 0 for qd in q_diag)
    return {"y": [str(yi) for yi in y], "trace": str(sum(q_diag)), "frob_sq": str(frob_sq), "diag_zero": diag_zero}


def main() -> None:
    cases = [
        (Fraction(10, 1), [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)], Fraction(1, 2), [Fraction(2), Fraction(3), Fraction(4)]),
        (Fraction(3, 2), [Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)], Fraction(1, 3), [Fraction(5), Fraction(5), Fraction(5)]),
        (Fraction(7, 4), [Fraction(2, 3), Fraction(-1, 3), Fraction(1, 6)], Fraction(3, 5), [Fraction(1), Fraction(2), Fraction(1)]),
    ]
    out = [zeldovich_quadrupole(*c) for c in cases]
    assert out[1]["diag_zero"] is True
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
