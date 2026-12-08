#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.11185 (turning codes of spanning paths)."""
import hashlib
import itertools
import json


def orient2d(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])


def turning_code(pts: list[tuple[int, int]], perm: tuple[int, ...]) -> str:
    out = []
    for i in range(len(perm) - 2):
        det = orient2d(pts[perm[i]], pts[perm[i + 1]], pts[perm[i + 2]])
        assert det != 0
        out.append("L" if det > 0 else "R")
    return "".join(out)


def mirror_code(w: str) -> str:
    return "".join("R" if ch == "L" else "L" for ch in reversed(w))


def all_frequencies(pts: list[tuple[int, int]]) -> dict[str, int]:
    n = len(pts)
    counts: dict[str, int] = {}
    for perm in itertools.permutations(range(n)):
        w = turning_code(pts, perm)
        counts[w] = counts.get(w, 0) + 1
    return counts


def integer_convex_set(n: int) -> list[tuple[int, int]]:
    # Points on integer parabola (i, i^2) are strictly convex & in general position
    return [(i, i * i) for i in range(n)]


def peeling_path_from_hull(
    pts: list[tuple[int, int]], start_idx: int, code: str
) -> tuple[int, ...]:
    """Constructive Peeling Lemma realization using convex hull tangents over Z^2."""
    n = len(pts)
    remaining = [i for i in range(n) if i != start_idx]
    path = [start_idx]
    cur = start_idx
    for ch in code:
        # Pick extreme ray around cur matching turn direction:
        # 'L' -> clockwise-most neighbor so all others lie strictly left (det > 0)
        # 'R' -> counterclockwise-most neighbor so all others lie strictly right (det < 0)
        chosen = None
        for cand in remaining:
            ok = True
            for other in remaining:
                if other == cand:
                    continue
                d = orient2d(pts[cur], pts[cand], pts[other])
                if ch == "L" and d <= 0:
                    ok = False
                    break
                if ch == "R" and d >= 0:
                    ok = False
                    break
            if ok:
                chosen = cand
                break
        assert chosen is not None
        path.append(chosen)
        remaining.remove(chosen)
        cur = chosen
    assert len(remaining) == 1
    path.append(remaining[0])
    assert turning_code(pts, tuple(path)) == code
    return tuple(path)


def main() -> None:
    checks = 0

    # 1. Convex position (Theorem 1) for n = 4, 5, 6, 7
    fact = 1
    for n in range(1, 4):
        fact *= n
    for n in range(4, 8):
        fact *= n
        pts = integer_convex_set(n)
        freqs = all_frequencies(pts)
        assert len(freqs) == (1 << (n - 2))
        assert sum(freqs.values()) == fact
        l_zig = "".join("L" if i % 2 == 0 else "R" for i in range(n - 2))
        r_zig = "".join("R" if i % 2 == 0 else "L" for i in range(n - 2))
        assert freqs[l_zig] == n
        assert freqs[r_zig] == n
        for w, c in freqs.items():
            assert mirror_code(w) in freqs
            assert freqs[mirror_code(w)] == c
            if w not in (l_zig, r_zig):
                assert c >= n * (n - 2)
            checks += 1

    # 2. Wheel point set of size n=6 (pentagon on rational/integer circle + center) -> 2*(n-1) zigzags
    # Rational unit circle points (1-t^2, 2t)/(1+t^2) scaled by common denominator:
    # (15, 0), (12, 9), (-12, 9), (-12, -9), (12, -9) and center (0, 1) -> check general position!
    wheel = [(60, 0), (36, 48), (-36, 48), (-48, -36), (36, -48), (1, 2)]
    w_freqs = all_frequencies(wheel)
    l_zig6 = "LRLR"
    r_zig6 = "RLRL"
    assert w_freqs[l_zig6] == 2 * (len(wheel) - 1)
    assert w_freqs[r_zig6] == 2 * (len(wheel) - 1)
    checks += 2

    # 3. Peeling Lemma explicit verification on non-convex 7-point set for ALL 2^5 = 32 codes
    nonconvex = [(0, 0), (10, 0), (20, 3), (17, 15), (3, 18), (6, 4), (11, 7)]
    # Start vertex (0,0) (index 0) is on convex hull
    for mask in range(1 << 5):
        code = "".join("L" if (mask >> i) & 1 == 0 else "R" for i in range(5))
        p = peeling_path_from_hull(nonconvex, 0, code)
        assert len(set(p)) == 7
        checks += 1

    # 4. Asymmetric L-zigzag vs R-zigzag integer realization on 8 points (parabola + 2 interior points)
    asym_pts = [(1000 * i, 1000 * i * i) for i in range(6)] + [(500, 1100), (2200, 6100)]
    asym_l = 0
    asym_r = 0
    for perm in itertools.permutations(range(8)):
        w = turning_code(asym_pts, perm)
        if w == "LRLRLR":
            asym_l += 1
        elif w == "RLRLRL":
            asym_r += 1
    assert asym_l == 52 and asym_r == 56 and asym_l != asym_r
    checks += 3

    payload = {
        "arxiv_id": "2612.11185",
        "convex_n7_lzig": 7,
        "wheel_n6_zig": w_freqs[l_zig6],
        "asym8_L_zig": asym_l,
        "asym8_R_zig": asym_r,
        "checks": checks,
    }
    cert_sha = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode("utf-8")
    ).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
