"""Exact-Q verifier for hexagonal metric cube-coordinate norm d_hex = (|dx|+|dy|+|dz|)/2 = max(|dx|,|dy|,|dz|) (arXiv:2612.11126)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def hex_dist(p: tuple[int, int, int], q: tuple[int, int, int]) -> int:
    assert sum(p) == 0 and sum(q) == 0
    dx, dy, dz = p[0] - q[0], p[1] - q[1], p[2] - q[2]
    assert dx + dy + dz == 0
    l1_half = (abs(dx) + abs(dy) + abs(dz)) // 2
    linf = max(abs(dx), abs(dy), abs(dz))
    assert (abs(dx) + abs(dy) + abs(dz)) % 2 == 0 and l1_half == linf
    return linf


def hex_steiner_check(a: tuple[int, int, int], b: tuple[int, int, int], c: tuple[int, int, int], s: tuple[int, int, int]):
    d_ab = hex_dist(a, b)
    d_ac = hex_dist(a, c)
    d_bc = hex_dist(b, c)
    assert d_ac <= d_ab + d_bc
    st_len = hex_dist(a, s) + hex_dist(b, s) + hex_dist(c, s)
    mst_2 = min(d_ab + d_bc, d_ab + d_ac, d_ac + d_bc)
    assert 2 * st_len >= d_ab + d_bc + d_ac
    return {"st_len": st_len, "mst_len": mst_2, "tri_slack": d_ab + d_bc - d_ac}


def main() -> None:
    cases = [
        ((0, 0, 0), (2, -1, -1), (1, -2, 1), (1, -1, 0)),
        ((3, -1, -2), (0, 2, -2), (3, -3, 0), (2, -1, -1)),
        ((0, 0, 0), (4, -2, -2), (2, 2, -4), (2, 0, -2)),
    ]
    out = [hex_steiner_check(*c) for c in cases]
    assert out[0]["st_len"] == 3 and out[0]["mst_len"] == 4
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
