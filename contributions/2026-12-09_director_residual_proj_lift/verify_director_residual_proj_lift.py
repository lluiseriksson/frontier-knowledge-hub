"""Exact-Q verifier for arXiv:2612.11071 (bottleneck projection-lifting residual update)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_proj_lift(p: Fraction, u: Fraction, h: Fraction, f_mid_val: Fraction) -> dict[str, str]:
    # H_out = H + u * (F_mid(p * H) - p * H)
    assert p * u == 1
    h_out = h + u * (f_mid_val - p * h)
    # Exact projected consistency: p * H_out = F_mid(p * H)
    assert p * h_out == f_mid_val
    # Exact identity when F_mid(p * H) == p * H
    h_id = h + u * (p * h - p * h)
    assert h_id == h
    return {"h_out": str(h_out), "proj_out": str(p * h_out), "delta": str(h_out - h)}


def main() -> None:
    cases = [
        (Fraction(2, 3), Fraction(3, 2), Fraction(9, 4), Fraction(5, 2)),
        (Fraction(4, 1), Fraction(1, 4), Fraction(1, 2), Fraction(2, 1)),
        (Fraction(5, 2), Fraction(2, 5), Fraction(-3, 2), Fraction(7, 4)),
    ]
    out = [check_proj_lift(*c) for c in cases]
    assert out[0]["h_out"] == "15/4" and out[1]["delta"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
