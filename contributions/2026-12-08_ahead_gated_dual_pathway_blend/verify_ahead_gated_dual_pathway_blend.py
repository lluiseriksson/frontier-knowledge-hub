"""Exact-Q verifier for AHEAD convex gated blend E_final = g*E_glob + (1-g)*E_loc bounds (arXiv:2612.11236)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ahead_check(g: Fraction, e_glob: list[Fraction], e_loc: list[Fraction]):
    assert 0 <= g <= 1
    e_final = [g * a + (1 - g) * b for a, b in zip(e_glob, e_loc)]
    for f_i, a_i, b_i in zip(e_final, e_glob, e_loc):
        assert min(a_i, b_i) <= f_i <= max(a_i, b_i)
    return {"g": str(g), "e_final": [str(x) for x in e_final]}


def main() -> None:
    cases = [
        (Fraction(3, 5), [Fraction(2, 1), Fraction(-1, 2)], [Fraction(0, 1), Fraction(3, 2)]),
        (Fraction(0, 1), [Fraction(5, 3), Fraction(1, 4)], [Fraction(2, 3), Fraction(-3, 4)]),
        (Fraction(1, 1), [Fraction(5, 3), Fraction(1, 4)], [Fraction(2, 3), Fraction(-3, 4)]),
    ]
    out = [ahead_check(*c) for c in cases]
    assert out[1]["e_final"] == ["2/3", "-3/4"] and out[2]["e_final"] == ["5/3", "1/4"]
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
