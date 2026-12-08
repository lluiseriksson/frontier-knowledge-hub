"""Exact-Q verifier for Peekaboo UAV visibility rate VR in [0, 1], occlusion complement, and drift hinge (arXiv:2612.11224)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def uav_check(vis_durations: list[Fraction], episode_lens: list[Fraction], dr_k: Fraction, dr_0: Fraction):
    vr = sum(vis_durations) / sum(episode_lens)
    occ = sum(d - v for d, v in zip(episode_lens, vis_durations)) / sum(episode_lens)
    assert 0 <= vr <= 1
    assert vr + occ == 1
    rdg_term = max(Fraction(0), dr_k - dr_0) / dr_0
    assert rdg_term >= 0
    return {"vr": str(vr), "occ": str(occ), "rdg_term": str(rdg_term)}


def main() -> None:
    cases = [
        ([Fraction(4, 1), Fraction(7, 2)], [Fraction(5, 1), Fraction(5, 1)], Fraction(9, 2), Fraction(3, 1)),
        ([Fraction(5, 1), Fraction(5, 1)], [Fraction(5, 1), Fraction(5, 1)], Fraction(2, 1), Fraction(4, 1)),
        ([Fraction(0, 1), Fraction(0, 1)], [Fraction(4, 1), Fraction(6, 1)], Fraction(5, 1), Fraction(5, 1)),
    ]
    out = [uav_check(*c) for c in cases]
    assert out[1]["vr"] == "1" and out[1]["rdg_term"] == "0" and out[2]["vr"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
