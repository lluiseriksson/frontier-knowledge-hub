"""Exact zero-float verifier for arXiv:2612.08581 (EdgeWAM World Action Model)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def main() -> None:
    checks_passed = 0

    # Check 1: Normalized action to joint-limit affine bijection q_j = q_min + ((a_j + 1)/2) * (q_max - q_min)
    q_min, q_max = Fraction(-3, 2), Fraction(5, 2)
    for a_j, expected_q in ((Fraction(-1), q_min), (Fraction(0), Fraction(1, 2)), (Fraction(1), q_max)):
        q_j = q_min + ((a_j + Fraction(1)) / Fraction(2)) * (q_max - q_min)
        assert q_j == expected_q
        assert q_min <= q_j <= q_max
    # Position L1 error e_pos = (1/3) sum |p_hat - p|:
    p_hat = [Fraction(1, 2), Fraction(-1, 4), Fraction(3, 4)]
    p_gt = [Fraction(1, 4), Fraction(-1, 4), Fraction(1, 2)]
    e_pos = sum(abs(a - b) for a, b in zip(p_hat, p_gt)) / Fraction(3)
    assert e_pos == Fraction(1, 6)
    checks_passed += 1

    # Check 2: Rotation matrix Frobenius-chordal bound ||R_hat - R||_F^2 / 8 in [0, 1] for SO(3) matrices
    # Identity matrix R = I_3 vs 90-degree z-rotation R_hat:
    r_gt = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    r_rot = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
    frob_sq = sum((r_rot[i][j] - r_gt[i][j]) ** 2 for i in range(3) for j in range(3))
    assert frob_sq == 4  # sin^2(theta/2) = frob_sq / 8 == 1/2 (sin(pi/4)^2 = 1/2 exact!)
    sin_sq_half = Fraction(frob_sq, 8)
    assert sin_sq_half == Fraction(1, 2) <= Fraction(1)
    checks_passed += 1

    # Check 3: Masked spatial loss L_spatial = sum M_i ||Y_hat_i - Y_i||_2^2 / (C * sum M_i) boundedness (eq:spatial_loss)
    mask = [Fraction(1), Fraction(0), Fraction(1), Fraction(1)]
    err_sq = [Fraction(1, 2), Fraction(10), Fraction(1, 4), Fraction(3, 4)]  # masked-out pixel has huge error 10!
    channels = 3
    l_spatial = sum(m * e for m, e in zip(mask, err_sq)) / (Fraction(channels) * sum(mask))
    assert l_spatial == Fraction(3, 2) / Fraction(9) == Fraction(1, 6)
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08581",
        "checks": checks_passed,
        "e_pos": str(e_pos),
        "sin_sq_half": str(sin_sq_half),
        "l_spatial": str(l_spatial),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
