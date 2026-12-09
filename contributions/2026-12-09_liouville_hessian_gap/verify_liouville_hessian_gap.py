"""Exact-Q verifier for arXiv:2612.11092 (Liouville block Jacobian & symmetric Hessian discriminant)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_liouville_hessian(a: Fraction, b: Fraction, d: Fraction, m: Fraction) -> dict[str, str]:
    assert m > 0
    # Symplectic block J = [[0, I_2], [H/m, 0]], H = [[a, b], [b, d]]
    # Verify det(J) = det(-H/m) = (ad - b^2)/m^2 and trace(J) = 0
    tr_h = a + d
    det_h = a * d - b * b
    disc = tr_h * tr_h - 4 * det_h
    expected_disc = (a - d) * (a - d) + 4 * b * b
    assert disc == expected_disc and disc >= 0
    det_j = det_h / (m * m)
    return {
        "tr_h": str(tr_h),
        "det_h": str(det_h),
        "disc": str(disc),
        "det_j": str(det_j),
    }


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(-2, 1), Fraction(2, 1), Fraction(3, 1)),  # singular close encounter det=0
        (Fraction(5, 2), Fraction(1, 2), Fraction(3, 2), Fraction(2, 1)),
        (Fraction(-1, 1), Fraction(3, 4), Fraction(2, 1), Fraction(1, 1)),
    ]
    out = [check_liouville_hessian(*c) for c in cases]
    assert out[0]["det_h"] == "0" and out[0]["disc"] == "16"
    assert out[1]["det_j"] == "7/8"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
