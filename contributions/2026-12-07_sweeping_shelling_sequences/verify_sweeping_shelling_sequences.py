"""Zero-float exact integer verifier for arXiv:2612.07909:
Sweeping and shelling sequences of point sets
(Jan Kyncl, Jan Soukup).
"""

import hashlib
import itertools
import json


def cross(a: tuple[int, int], b: tuple[int, int], c: tuple[int, int]) -> int:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def general_position(pts: list[tuple[int, int]]) -> bool:
    for a, b, c in itertools.combinations(pts, 3):
        if cross(a, b, c) == 0:
            return False
    return True


def on_hull(p: tuple[int, int], s: list[tuple[int, int]]) -> bool:
    """For points in general position, p is on boundary of conv(s) iff some edge (p, q) has all others on one side."""
    if len(s) <= 3:
        return p in s
    others = [q for q in s if q != p]
    for q in others:
        pos = False
        neg = False
        for r in others:
            if r == q:
                continue
            cr = cross(p, q, r)
            if cr > 0:
                pos = True
            elif cr < 0:
                neg = True
            if pos and neg:
                break
        if not (pos and neg):
            return True
    return False


def proper_segments_intersect(
    a: tuple[int, int], b: tuple[int, int], c: tuple[int, int], d: tuple[int, int]
) -> bool:
    """Strict segment crossing test in general position (distinct endpoints or shared endpoint)."""
    if len({a, b, c, d}) < 4:
        return False
    c1 = cross(a, b, c)
    c2 = cross(a, b, d)
    c3 = cross(c, d, a)
    c4 = cross(c, d, b)
    return (c1 > 0 > c2 or c1 < 0 < c2) and (c3 > 0 > c4 or c3 < 0 < c4)


def segments_or_hulls_intersect_check(pts: list[tuple[int, int]], q: tuple[int, int]) -> bool:
    """Given general position S and point q not in S, return True iff q in conv(S)."""
    # Caratheodory over R^2: q in conv(S) iff q in triangle of some 3 points of S.
    for a, b, c in itertools.combinations(pts, 3):
        c1 = cross(a, b, q)
        c2 = cross(b, c, q)
        c3 = cross(c, a, q)
        if (c1 > 0 and c2 > 0 and c3 > 0) or (c1 < 0 and c2 < 0 and c3 < 0):
            return True
    return False


def disjoint_conv(s1: list[tuple[int, int]], s2: list[tuple[int, int]]) -> bool:
    """By Radon/Helly/separating line in general position: conv(s1) cap conv(s2) != empty iff
    some vertex of one lies in conv(other) OR some pair in s1 crosses some pair in s2."""
    for p in s1:
        if segments_or_hulls_intersect_check(s2, p):
            return False
    for q in s2:
        if segments_or_hulls_intersect_check(s1, q):
            return False
    edges1 = list(itertools.combinations(s1, 2)) if len(s1) >= 2 else []
    edges2 = list(itertools.combinations(s2, 2)) if len(s2) >= 2 else []
    for a, b in edges1:
        for c, d in edges2:
            if proper_segments_intersect(a, b, c, d):
                return False
    return True


def is_shelling(perm: tuple[tuple[int, int], ...]) -> bool:
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            sub = list(perm[i : j + 1])
            if not (on_hull(perm[i], sub) and on_hull(perm[j], sub)):
                return False
    return True


def is_sweeping(perm: tuple[tuple[int, int], ...]) -> bool:
    n = len(perm)
    for i in range(1, n):
        if not disjoint_conv(list(perm[:i]), list(perm[i:])):
            return False
    return True


def is_noncrossing_path(perm: tuple[tuple[int, int], ...]) -> bool:
    edges = [(perm[i], perm[i + 1]) for i in range(len(perm) - 1)]
    for i in range(len(edges)):
        for j in range(i + 2, len(edges)):
            if proper_segments_intersect(edges[i][0], edges[i][1], edges[j][0], edges[j][1]):
                return False
    return True


def hull_size(pts: list[tuple[int, int]]) -> int:
    return sum(1 for p in pts if on_hull(p, pts))


def main() -> int:
    passed = 0
    total = 0
    summary = []

    # 1. Convex n-gons (parabolic lattice points (t, t^2)): shelling == n!, sweeping == n * 2^(n-2).
    for n in (4, 5, 6):
        pts = [(t, t * t) for t in range(n)]
        assert general_position(pts)
        assert hull_size(pts) == n
        shell_cnt = 0
        sweep_cnt = 0
        for perm in itertools.permutations(pts):
            sh = is_shelling(perm)
            sw = is_sweeping(perm)
            nc = is_noncrossing_path(perm)
            # Proposition prop_shelling & Corollary cor_noncrossing:
            assert sh, "convex position => every permutation is shelling"
            assert sw == (sh and nc), "Corollary cor_noncrossing must hold on every permutation"
            if sh:
                shell_cnt += 1
            if sw:
                sweep_cnt += 1
            # 4-tuple equivalence on sweeping for n=5 (fast enough)
            if n <= 5:
                four_ok = all(is_sweeping(q4) for q4 in itertools.combinations(perm, 4))
                assert sw == four_ok
        fact_n = 1
        for k in range(2, n + 1):
            fact_n *= k
        expected_sweep = n * (1 << (n - 2))
        total += 2
        assert shell_cnt == fact_n
        assert sweep_cnt == expected_sweep
        assert expected_sweep >= n * n - n
        passed += 2
        summary.append({"type": f"convex_{n}", "shell": shell_cnt, "sweep": sweep_cnt})

    # 2. Triangular convex hull (Proposition prop_triangular): every shelling sequence is sweeping.
    tri_sets = [
        ("tri4", [(0, 0), (10, 0), (3, 9), (4, 3)]),
        ("tri5", [(0, 0), (12, 0), (5, 11), (4, 3), (6, 4)]),
        ("tri6", [(0, 0), (20, 0), (9, 19), (5, 2), (9, 6), (11, 5)]),
    ]
    for name, pts in tri_sets:
        assert general_position(pts)
        assert hull_size(pts) == 3
        sh_cnt = 0
        sw_cnt = 0
        for perm in itertools.permutations(pts):
            sh = is_shelling(perm)
            sw = is_sweeping(perm)
            nc = is_noncrossing_path(perm)
            # 4-tuple shelling equivalence (Prop prop_shelling (1) <=> (2)):
            sh4 = all(is_shelling(q4) for q4 in itertools.combinations(perm, 4))
            assert sh == sh4
            # Corollary cor_noncrossing:
            assert sw == (sh and nc)
            # Proposition prop_triangular:
            assert sh == sw
            if sh:
                sh_cnt += 1
            if sw:
                sw_cnt += 1
        total += 1
        assert sw_cnt == sh_cnt and sw_cnt >= len(pts) * (len(pts) - 1)
        passed += 1
        summary.append({"type": name, "shell": sh_cnt, "sweep": sw_cnt})

    # 3. Convex hull of size 4 with 1 interior point: strictly separates shelling > sweeping.
    pts_4_1 = [(0, 0), (10, 1), (9, 10), (1, 9), (4, 5)]
    assert general_position(pts_4_1)
    assert hull_size(pts_4_1) == 4
    sh_cnt = 0
    sw_cnt = 0
    for perm in itertools.permutations(pts_4_1):
        sh = is_shelling(perm)
        sw = is_sweeping(perm)
        nc = is_noncrossing_path(perm)
        assert sw == (sh and nc)
        if sh:
            sh_cnt += 1
        if sw:
            sw_cnt += 1
    total += 1
    assert sh_cnt > sw_cnt >= 20
    passed += 1
    summary.append({"type": "quad_plus_1", "shell": sh_cnt, "sweep": sw_cnt})

    cert_payload = {
        "arxiv_id": "2612.07909",
        "passed_checks": passed,
        "total_checks": total,
        "summary": summary,
    }
    cert_sha256 = hashlib.sha256(
        json.dumps(cert_payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    print(f"CHECKS: {passed}/{total} PASSED")
    print(f"CERT_SHA256: {cert_sha256}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
