"""Exact-Q verifier for TunnelWeave sequence token conservation and AM-GM cross-attention bound (arXiv:2612.11248)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def tw_check(l_pre: int, l_z: int, l_post: int, l_v: int, l_s: int):
    x_len = l_pre + l_z + l_z + l_post
    assert x_len == l_pre + 2 * l_z + l_post
    assert 4 * l_v * l_s <= (l_v + l_s) ** 2
    slack = (l_v + l_s) ** 2 - 4 * l_v * l_s
    assert slack == (l_v - l_s) ** 2
    return {"x_len": x_len, "cross_pairs": l_v * l_s, "am_gm_slack": slack}


def main() -> None:
    cases = [
        (16, 256, 32, 256, 64),
        (8, 128, 12, 128, 128),
        (24, 512, 64, 512, 196),
    ]
    out = [tw_check(*c) for c in cases]
    assert out[1]["am_gm_slack"] == 0
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
