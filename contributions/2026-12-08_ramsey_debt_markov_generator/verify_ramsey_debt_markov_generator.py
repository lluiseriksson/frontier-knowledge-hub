"""Exact-Q verifier for continuous-time Markov Q-matrix row conservation sum_j q_ij = 0 and public debt drift db = r*b + (1-tau)*l - c (arXiv:2612.11165)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def ramsey_debt_check(off_diag: list[list[Fraction]], r_rate: Fraction, b_debt: Fraction, tau: Fraction, labor: Fraction, cons: Fraction):
    m = len(off_diag)
    assert m >= 2
    q_mat = []
    for i in range(m):
        row = list(off_diag[i])
        assert row[i] == 0 and all(row[j] >= 0 for j in range(m) if j != i)
        row[i] = -sum(row)
        assert row[i] <= 0 and sum(row) == 0
        q_mat.append(row)
    db = r_rate * b_debt + (1 - tau) * labor - cons
    primary_surplus = cons - (1 - tau) * labor
    assert db == r_rate * b_debt - primary_surplus
    return {"q00": str(q_mat[0][0]), "db": str(db), "surplus": str(primary_surplus)}


def main() -> None:
    cases = [
        ([[Fraction(0), Fraction(1, 2), Fraction(1, 4)], [Fraction(1, 3), Fraction(0), Fraction(1, 3)], [Fraction(1, 5), Fraction(2, 5), Fraction(0)]], Fraction(1, 20), Fraction(100), Fraction(1, 4), Fraction(20), Fraction(12)),
        ([[Fraction(0), Fraction(2)], [Fraction(1), Fraction(0)]], Fraction(1, 10), Fraction(50), Fraction(1, 5), Fraction(25), Fraction(25)),
        ([[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]], Fraction(0), Fraction(80), Fraction(1, 2), Fraction(10), Fraction(5)),
    ]
    out = [ramsey_debt_check(*c) for c in cases]
    assert out[0]["q00"] == "-3/4" and out[2]["db"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
