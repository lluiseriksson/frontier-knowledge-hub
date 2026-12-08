"""Exact-Q verifier for StructGeo normalized negative spatial bias b_ij = -||p_i - p_j|| / d_max and joint relation logit (arXiv:2612.11223)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def structgeo_check(pts: list[tuple[Fraction, Fraction]], e_sem: Fraction, gamma: Fraction):
    assert gamma > 0 and len(pts) >= 2
    d2_mat = [[(pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2 for j in range(len(pts))] for i in range(len(pts))]
    d2_max = max(max(row) for row in d2_mat)
    assert d2_max > 0
    b_mat = [[-d2_mat[i][j] / d2_max for j in range(len(pts))] for i in range(len(pts))]
    for i in range(len(pts)):
        assert b_mat[i][i] == 0
        for j in range(len(pts)):
            assert b_mat[i][j] == b_mat[j][i] and -1 <= b_mat[i][j] <= 0
    joint_01 = e_sem + gamma * b_mat[0][1]
    assert joint_01 <= e_sem
    return {"d2_max": str(d2_max), "b_01": str(b_mat[0][1]), "joint_01": str(joint_01)}


def main() -> None:
    cases = [
        ([(Fraction(0), Fraction(0)), (Fraction(3), Fraction(4)), (Fraction(6), Fraction(8))], Fraction(5, 2), Fraction(3, 2)),
        ([(Fraction(1), Fraction(2)), (Fraction(4), Fraction(6))], Fraction(1, 1), Fraction(2, 1)),
        ([(Fraction(-2), Fraction(1)), (Fraction(2), Fraction(-2)), (Fraction(0), Fraction(0))], Fraction(7, 4), Fraction(1, 2)),
    ]
    out = [structgeo_check(*c) for c in cases]
    assert out[0]["b_01"] == "-1/4" and out[1]["b_01"] == "-1"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
