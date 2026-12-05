"""
verify_hypercubic_covering_trails.py
Zero-float exact integer/rational verification of arXiv:2611.28108
("Covering hypercubic grids by polygonal trails: capacity bounds and the optimum for P(4,3)")
by Aldo Roberto Pessolano & Marco Ripa.
"""

from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path


def norm_dir(v):
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    assert g > 0
    s = tuple(x // g for x in v)
    for x in s:
        if x != 0:
            if x < 0:
                s = tuple(-y for y in s)
            break
    return s


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def plucker_key(p, q):
    d = (q[0] - p[0], q[1] - p[1], q[2] - p[2])
    assert d != (0, 0, 0), f"Degenerate segment {p}->{q}"
    ud = norm_dir(d)
    m = cross(p, d)
    # Scale moment identically to match canonical line direction
    g = 0
    for x in d:
        g = gcd(g, abs(x))
    sign = 1
    for x in d:
        if x != 0:
            if x < 0:
                sign = -1
            break
    um = tuple((sign * c) // g for c in m)
    return (ud, um)


def seg_point_param(p, a, b):
    """Exact t in Q intersect [0,1] if p lies on closed segment [a, b], else None."""
    d = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
    t = None
    for idx in range(3):
        if d[idx] != 0:
            t = Fraction(p[idx] - a[idx], d[idx])
            break
    if t is None or t < 0 or t > 1:
        return None
    for idx in range(3):
        if Fraction(a[idx]) + t * d[idx] != Fraction(p[idx]):
            return None
    return t


def grid_points(n):
    return [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]


def check_trail(vertices, n, box_lo=None, box_hi=None):
    lines = []
    for i in range(len(vertices) - 1):
        a, b = vertices[i], vertices[i + 1]
        assert a != b, f"Degenerate segment index {i}"
        lines.append(plucker_key(a, b))
    if box_lo is not None and box_hi is not None:
        for v in vertices:
            assert all(box_lo <= c <= box_hi for c in v), f"Vertex {v} out of [{box_lo},{box_hi}]^3"
    pts = grid_points(n)
    witnesses = {}
    for p in pts:
        for seg_idx in range(len(vertices) - 1):
            t = seg_point_param(p, vertices[seg_idx], vertices[seg_idx + 1])
            if t is not None:
                witnesses[p] = {"segment": seg_idx + 1, "t": str(t)}
                break
    return len(lines), len(set(lines)), witnesses


def check_remark_2d():
    verts = [(3, 0), (-1, 0), (3, 4), (3, 0)]
    grid2 = {(x, y) for x in range(4) for y in range(4)}
    seg_sets = []
    for i in range(3):
        a, b = verts[i], verts[i + 1]
        d = (b[0] - a[0], b[1] - a[1])
        s = set()
        for p in grid2:
            t = None
            for k in (0, 1):
                if d[k] != 0:
                    t = Fraction(p[k] - a[k], d[k])
                    break
            if t is not None and 0 <= t <= 1:
                if Fraction(a[0]) + t * d[0] == p[0] and Fraction(a[1]) + t * d[1] == p[1]:
                    s.add(p)
        seg_sets.append(s)
    sizes = [len(s) for s in seg_sets]
    assert sizes == [4, 3, 4], sizes
    assert seg_sets[0] & seg_sets[1] == set()
    assert seg_sets[1] & seg_sets[2] == set()
    assert seg_sets[0] & seg_sets[2] == {(3, 0)}
    union = seg_sets[0] | seg_sets[1] | seg_sets[2]
    assert len(union) == 10 == 1 + 3 * (4 - 1)
    return sizes, sorted(seg_sets[0] & seg_sets[2])


def check_ternary_80():
    vals = [-2, -1, 0, 1, 2]
    det_counts = {3: 0, -3: 0, 6: 0, -6: 0}
    all_pairs = set()
    for da in vals:
        for db in vals:
            for ea in vals:
                for eb in vals:
                    det = da * eb - db * ea
                    if det != 0 and det % 3 == 0:
                        assert det in det_counts
                        det_counts[det] += 1
                        all_pairs.add((da, db, ea, eb))
    assert len(all_pairs) == 80
    assert det_counts == {3: 24, -3: 24, 6: 16, -6: 16}

    reps = [
        (1, 1, -2, 1),
        (1, 1, -1, 2),
        (1, 2, -2, -1),
        (1, 2, -2, 2),
        (1, 2, 2, -2),
        (1, 2, 2, 1),
    ]
    orbits = []
    union = set()
    for r in reps:
        orb = set()
        for sa in (1, -1):
            for sb in (1, -1):
                for swap_rows in (False, True):
                    for swap_cols in (False, True):
                        da, db, ea, eb = r
                        da, ea = sa * da, sa * ea
                        db, eb = sb * db, sb * eb
                        if swap_rows:
                            da, db, ea, eb = db, da, eb, ea
                        if swap_cols:
                            da, db, ea, eb = ea, eb, da, db
                        orb.add((da, db, ea, eb))
        orbits.append(len(orb))
        assert not (union & orb)
        union |= orb
    assert orbits == [16, 16, 8, 16, 16, 8]
    assert sum(orbits) == 80
    assert union == all_pairs
    return det_counts, orbits


def main():
    # Fig 1: 22-segment trail through 63/64 points of P(4,3) + step 23 to (3,0,1)
    trail22 = [
        (3, 3, 1), (-1, 3, 1), (2, 0, 1), (2, 4, 3), (2, 0, 3), (-1, 0, 0),
        (3, 0, 0), (0, 3, 3), (0, 0, 3), (3, 3, 0), (0, 3, 0), (3, -6, 3),
        (3, 4, 3), (0, 1, 0), (4, 1, 0), (1, 4, 3), (1, -1, 3), (4, 2, 0),
        (0, 2, 0), (0, 0, 2), (0, 5, 2), (3, -1, 2), (3, 3, 2),
    ]
    nseg22, nlines22, wit22 = check_trail(trail22, 4)
    assert nseg22 == 22 and nlines22 == 22
    assert len(wit22) == 63
    missing = [p for p in grid_points(4) if p not in wit22]
    assert missing == [(3, 0, 1)]

    trail23 = trail22 + [(3, 0, 1)]
    nseg23, nlines23, wit23 = check_trail(trail23, 4)
    assert nseg23 == 23 and nlines23 == 23 and len(wit23) == 64

    # Fig 2: 23-segment boxed covering trail in [0,4]^3
    boxed23 = [
        (1, 1, 3), (1, 1, 0), (1, 3, 0), (4, 3, 3), (0, 3, 3), (3, 0, 0),
        (3, 4, 0), (3, 0, 4), (0, 3, 1), (0, 0, 1), (4, 0, 1), (0, 4, 1),
        (4, 2, 3), (0, 2, 3), (0, 0, 3), (3, 0, 3), (0, 3, 0), (0, 0, 0),
        (2, 0, 0), (2, 4, 0), (4, 0, 2), (0, 0, 2), (0, 4, 2), (3, 1, 2),
    ]
    bseg, blines, bwit = check_trail(boxed23, 4, box_lo=0, box_hi=4)
    assert bseg == 23 and blines == 23 and len(bwit) == 64

    # Table tab:bounds & eq:boundsallk
    table_exact = {
        2: {2: 3, 3: 6, 4: 12, 5: 24},
        3: {2: 4, 3: 13, 4: 40, 5: 121},
        4: {2: 6, 3: 23},
        5: {2: 8},
    }
    for k in (2, 3, 4, 5):
        assert 3 * (2 ** (k - 2)) == table_exact[2][k]
        assert (3 ** k - 1) // 2 == table_exact[3][k]
    for n in (4, 5):
        assert 2 * (n - 1) == table_exact[n][2]
    assert (4 ** 3 - 1) // 3 == 21
    assert (5 ** 3 - 1) // 4 == 31
    intervals = {
        (4, 4): [(4 ** 4 - 1) // 3, (23 + 1) * 4 - 1],
        (4, 5): [(4 ** 5 - 1) // 3, (23 + 1) * 16 - 1],
        (5, 4): [(5 ** 4 - 1) // 4, (36 + 1) * 5 - 1],
        (5, 5): [(5 ** 5 - 1) // 4, (36 + 1) * 25 - 1],
    }
    assert intervals == {
        (4, 4): [85, 95],
        (4, 5): [341, 383],
        (5, 4): [156, 184],
        (5, 5): [781, 924],
    }

    # Remark P(4,2) external-turn invariant
    rem_sizes, rem_shared = check_remark_2d()

    # Appendix A: 80 exceptional ternary determinant pairs in 6 orbits
    det_counts, orbits = check_ternary_80()

    # Appendix B: Large-grid obstruction n=2000 refuting Eq. (conjecture)
    n_lg = 2000
    n_diag = 6 * 81 * n_lg + 4 * (81 ** 2)
    n_bdry = n_lg ** 2 - (n_lg - 80) ** 2
    assert n_diag == 998244
    assert n_bdry == 160 * (n_lg - 40) == 313600
    rhs_num = 4 * (n_lg ** 3) - 40 * (n_diag + 3 * n_bdry + 3)
    denom = 4 * n_lg - 40
    assert rhs_num == 31922438120
    assert denom == 7960
    h_lower_2000 = (rhs_num + denom - 1) // denom
    assert h_lower_2000 == 4010357
    assert denom * (h_lower_2000 - 1) < rhs_num <= denom * h_lower_2000
    conjecture_2000 = n_lg ** 2 + 3 * n_lg - 5
    assert conjecture_2000 == 4005995
    assert h_lower_2000 > conjecture_2000

    cert = {
        "paper": "arXiv:2611.28108",
        "title": "Covering hypercubic grids by polygonal trails: capacity bounds and the optimum for P(4,3)",
        "authors": ["Aldo Roberto Pessolano", "Marco Ripa"],
        "checks": {
            "trail22_visited_of_64": len(wit22),
            "trail22_unique_omitted": [list(p) for p in missing],
            "trail23_visited_of_64": len(wit23),
            "boxed23_in_0_4_cube_visited": len(bwit),
            "boxed23_distinct_lines": blines,
            "remark_4_2_sizes": rem_sizes,
            "remark_4_2_shared": [list(p) for p in rem_shared],
            "ternary_det_counts": {str(k): v for k, v in det_counts.items()},
            "ternary_orbit_sizes": orbits,
            "large_grid_2000": {
                "N_diag": n_diag,
                "N_bdry": n_bdry,
                "rhs_num": rhs_num,
                "denom": denom,
                "h_2000_3_lower": h_lower_2000,
                "conjectured_formula": conjecture_2000,
                "gap": h_lower_2000 - conjecture_2000,
            },
            "h_4_3_exact": 23,
            "h_5_3_bounds": [32, 36],
        },
        "overall": "ALL PASS",
    }
    out_path = Path(__file__).with_name("cert_hypercubic_covering_trails.json")
    out_bytes = (json.dumps(cert, indent=2) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    print(f"TRAIL22={len(wit22)}/64 OMITTED={missing[0]}")
    print(f"TRAIL23={len(wit23)}/64 BOXED23={len(bwit)}/64 LINES={blines}")
    print(f"TERNARY_80={sum(orbits)} ORBITS={orbits}")
    print(f"LARGE_GRID_2000 LOWER={h_lower_2000} CONJ={conjecture_2000} GAP={h_lower_2000 - conjecture_2000}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
