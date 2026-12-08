"""Exact-Q verifier for stereo projection disparity u_L - u_R = f*B/z and TSDF surface variance floor (arXiv:2612.11133)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def stereo_tsdf_check(f: Fraction, base: Fraction, cx: Fraction, x: Fraction, z: Fraction, alpha: Fraction, sz: Fraction, sig_floor: Fraction):
    assert f > 0 and base > 0 and z > 0 and sz >= 0 and sig_floor >= 0
    u_l = f * x / z + cx
    u_r = f * (x - base) / z + cx
    disp = u_l - u_r
    assert disp == f * base / z and disp > 0
    var_v = (alpha * sz) ** 2 + sig_floor ** 2
    assert var_v >= sig_floor ** 2
    return {"disp": str(disp), "z_rec": str(f * base / disp), "var_v": str(var_v)}


def main() -> None:
    cases = [
        (Fraction(500, 1), Fraction(1, 5), Fraction(320, 1), Fraction(3, 1), Fraction(5, 1), Fraction(2, 1), Fraction(1, 10), Fraction(3, 10)),
        (Fraction(400, 1), Fraction(1, 4), Fraction(256, 1), Fraction(0, 1), Fraction(2, 1), Fraction(0, 1), Fraction(1, 5), Fraction(1, 2)),
        (Fraction(600, 1), Fraction(1, 2), Fraction(400, 1), Fraction(-2, 1), Fraction(3, 1), Fraction(1, 2), Fraction(2, 5), Fraction(0, 1)),
    ]
    out = [stereo_tsdf_check(*c) for c in cases]
    assert out[0]["disp"] == "20" and out[1]["var_v"] == "1/4"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
