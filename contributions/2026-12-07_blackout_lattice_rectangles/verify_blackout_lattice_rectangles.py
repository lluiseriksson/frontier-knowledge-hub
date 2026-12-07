#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.06440 (Maximum blackout preserving lattice rectangles)."""

import hashlib
import itertools
import json


def all_grid_rectangles(h: int, m: int) -> list[frozenset[tuple[int, int]]]:
    """Enumerate all positive-area rectangles (axis-aligned & tilted) in {1..m} x {1..h}."""
    pts = [(c, r) for c in range(1, m + 1) for r in range(1, h + 1)]
    pts_set = set(pts)
    rects: set[frozenset[tuple[int, int]]] = set()
    # A rectangle has 3 points (x, y, z) with (y - x) . (z - x) = 0 and nonzero area, fourth w = y + z - x
    for x, y, z in itertools.combinations(pts, 3):
        for p, q, r in ((x, y, z), (y, x, z), (z, x, y)):
            vx, vy = q[0] - p[0], q[1] - p[1]
            wx, wy = r[0] - p[0], r[1] - p[1]
            if (vx * wx + vy * wy) == 0 and (vx * wy - vy * wx) != 0:
                fourth = (q[0] + r[0] - p[0], q[1] + r[1] - p[1])
                if fourth in pts_set:
                    rects.add(frozenset((p, q, r, fourth)))
    return sorted(rects, key=lambda s: tuple(sorted(s)))


def main() -> None:
    h, m = 4, 6
    rects = all_grid_rectangles(h, m)
    assert len(rects) > 0

    # Paper's exact 10-point blackout on 4x6 grid (sec1_intro line 153):
    # cols 1..6: {3,4}, {1,3}, {1}, {1}, {1,2}, {2,4}
    cols_valid = [{3, 4}, {1, 3}, {1}, {1}, {1, 2}, {2, 4}]
    S_valid = {(c + 1, r) for c, rs in enumerate(cols_valid) for r in rs}
    assert len(S_valid) == 10  # f(4, 6) = m + q_4 = 6 + 4 = 10

    presentations = [frozenset(rect - S_valid) for rect in rects]
    assert len(set(presentations)) == len(rects), "Valid blackout must distinguish all rectangles!"

    # Swap columns 1 and 2 (line 156): axis-aligned still valid, tilted collides!
    cols_bad = [{1, 3}, {3, 4}, {1}, {1}, {1, 2}, {2, 4}]
    S_bad = {(c + 1, r) for c, rs in enumerate(cols_bad) for r in rs}
    r_tilted = frozenset({(1, 3), (2, 4), (4, 2), (3, 1)})
    r_axis = frozenset({(4, 1), (4, 2), (5, 1), (5, 2)})
    assert r_tilted in rects and r_axis in rects
    assert (r_tilted - S_bad) == {(4, 2)} and (r_axis - S_bad) == {(4, 2)}

    # Row bound q_h = floor(h^2 / 4) and lower bound m_h >= q_h + floor((q_h - 1)/h) (5 <= h <= 12)
    q_h = {k: (k * k) // 4 for k in range(3, 13)}
    assert q_h[4] == 4 and q_h[5] == 6 and q_h[6] == 9
    for k in range(5, 13):
        assert q_h[k] + (q_h[k] - 1) // k > q_h[k]

    witness = {
        "arxiv_id": "2612.06440",
        "grid_4x6_rectangles": len(rects),
        "valid_blackout_size": len(S_valid),
        "swapped_collision_verified": True,
        "q_4_5_6": [q_h[4], q_h[5], q_h[6]],
    }
    cert = hashlib.sha256(json.dumps(witness, sort_keys=True).encode("utf-8")).hexdigest()
    print(json.dumps(witness, sort_keys=True))
    print(f"CERT_SHA256: {cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
