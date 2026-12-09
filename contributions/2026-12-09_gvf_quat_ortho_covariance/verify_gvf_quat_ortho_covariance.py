"""Exact-Q verifier for arXiv:2612.11094 (3DGS quaternion rotation orthogonality & congruence)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_quat_cov(q: tuple[Fraction, Fraction, Fraction, Fraction], scales: tuple[Fraction, Fraction, Fraction]) -> dict[str, str]:
    qr, qi, qj, qk = q
    n = qr * qr + qi * qi + qj * qj + qk * qk
    assert n > 0
    r00 = (qr * qr + qi * qi - qj * qj - qk * qk) / n
    r10 = 2 * (qi * qj + qr * qk) / n
    r20 = 2 * (qi * qk - qr * qj) / n
    r01 = 2 * (qi * qj - qr * qk) / n
    r11 = (qr * qr - qi * qi + qj * qj - qk * qk) / n
    r21 = 2 * (qj * qk + qr * qi) / n
    r02 = 2 * (qi * qk + qr * qj) / n
    r12 = 2 * (qj * qk - qr * qi) / n
    r22 = (qr * qr - qi * qi - qj * qj + qk * qk) / n
    R = [[r00, r01, r02], [r10, r11, r12], [r20, r21, r22]]
    # Verify R^T R = I
    for a in range(3):
        for b in range(3):
            dot = sum(R[k][a] * R[k][b] for k in range(3))
            assert dot == (1 if a == b else 0)
    sx, sy, sz = scales
    # Trace invariance tr(R S^2 R^T) = sx^2 + sy^2 + sz^2
    s_diag = [sx * sx, sy * sy, sz * sz]
    tr_cov = sum(sum(R[i][k] * s_diag[k] * R[i][k] for k in range(3)) for i in range(3))
    assert tr_cov == sum(s_diag)
    return {"norm_q_sq": str(n), "tr_cov": str(tr_cov)}


def main() -> None:
    cases = [
        ((Fraction(1, 1), Fraction(1, 2), Fraction(-1, 2), Fraction(1, 4)), (Fraction(2, 1), Fraction(3, 2), Fraction(1, 2))),
        ((Fraction(3, 5), Fraction(4, 5), Fraction(0, 1), Fraction(0, 1)), (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1))),
        ((Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)), (Fraction(3, 4), Fraction(5, 4), Fraction(7, 4))),
    ]
    out = [check_quat_cov(*c) for c in cases]
    assert out[1]["norm_q_sq"] == "1" and out[1]["tr_cov"] == "14"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
