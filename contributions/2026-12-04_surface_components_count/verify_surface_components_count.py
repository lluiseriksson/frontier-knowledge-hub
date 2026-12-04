#!/usr/bin/env python3
"""
Cycle #392 (6,800 Milestone!) — Exact Zero-Float Verifier for arXiv:2612.05005
Chaeryn Lee — "A Computational Approach to Counting the Number of Components of Surfaces"

Pure Python stdlib + fractions.Fraction ONLY (zero floating-point operations).
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Union-Find & Discrete Pseudogroup Orbit Counter
# ---------------------------------------------------------------------------
class UnionFind:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.comps = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra
            self.comps -= 1


def discrete_pseudogroup_orbits(
    N: int, pairings: List[Tuple[int, int, int, int, bool]]
) -> int:
    """
    Count orbits of discrete pairings on [1, N] (1-indexed inclusive).
    Each pairing is (a, b, c, d, orientation_preserving).
    """
    if N == 0:
        return 0
    uf = UnionFind(N)
    for a, b, c, d, pres in pairings:
        w = b - a + 1
        assert w == d - c + 1 and w >= 0
        if w == 0:
            continue
        assert 1 <= a <= b <= N and 1 <= c <= d <= N
        for k in range(w):
            src = (a - 1) + k
            dst = ((c - 1) + k) if pres else ((d - 1) - k)
            uf.union(src, dst)
    return uf.comps


def verify_discrete_gcd_lemmas() -> Dict[str, object]:
    pairs_checked = 0
    for u in range(1, 21):
        for v in range(1, 21):
            g = math.gcd(u, v)
            # Lemma gcd_pattern (lines 550-558): 3 orientation-reversing pairings on [1, 2u+2v]
            pg1 = [
                (1, u, u + 1, 2 * u, False),
                (2 * u + 1, 2 * u + v, 2 * u + v + 1, 2 * u + 2 * v, False),
                (1, u + v, u + v + 1, 2 * u + 2 * v, False),
            ]
            assert discrete_pseudogroup_orbits(2 * u + 2 * v, pg1) == g

            # Lemma 2 (lines 574-582): f, g orientation-reversing, h orientation-preserving on [1, 2u+v]
            pg2 = [
                (1, u, u + 1, 2 * u, False),
                (v + 1, u + v, u + v + 1, 2 * u + v, False),
                (1, v, 2 * u + 1, 2 * u + v, True),
            ]
            assert discrete_pseudogroup_orbits(2 * u + v, pg2) == g
            pairs_checked += 1

    # Also verify Example from Section 3.2 (lines 273-305): g: [0, 2x1] ~-> [2x2, 2x1+2x2]
    # Orbit count = 2*x2 if x1 <= x2, and x1 + x2 if x1 >= x2!
    sec32_checked = 0
    for x1 in range(1, 10):
        for x2 in range(1, 10):
            orb = discrete_pseudogroup_orbits(
                2 * x1 + 2 * x2,
                [(1, 2 * x1, 2 * x2 + 1, 2 * x1 + 2 * x2, False)],
            )
            expected = (2 * x2) if x1 <= x2 else (x1 + x2)
            assert orb == expected
            sec32_checked += 1

    return {"gcd_lemma_pairs_verified": pairs_checked, "sec32_piecewise_checked": sec32_checked}


# ---------------------------------------------------------------------------
# 2. Full Table o9_41176_pseudogroups (42 Polynomial Pairings) & Table 2
# ---------------------------------------------------------------------------
# Each entry: ((a0,a1), (b0,b1), (c0,c1), (d0,d1), ori_preserving)
# Transcribed verbatim from Table o9_41176_pseudogroups (lines 419-462)
F0_PAIRINGS: List[Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int], Tuple[int, int], bool]] = [
    # Left column (lines 419-439)
    ((4, 10), (6, 10), (18, 22), (20, 22), False),
    ((6, 12), (8, 12), (18, 22), (20, 22), False),
    ((8, 14), (10, 14), (18, 22), (20, 22), True),
    ((12, 20), (14, 20), (18, 22), (20, 22), False),
    ((14, 20), (16, 20), (18, 22), (20, 22), True),
    ((14, 20), (16, 20), (18, 22), (20, 22), True),
    ((16, 22), (18, 22), (18, 22), (20, 22), False),
    ((10, 18), (14, 20), (14, 20), (18, 22), True),
    ((14, 20), (17, 21), (15, 21), (18, 22), False),
    ((4, 8), (6, 10), (16, 20), (18, 22), True),
    ((4, 8), (6, 10), (16, 20), (18, 22), True),
    ((3, 7), (4, 8), (17, 21), (18, 22), True),
    ((7, 13), (8, 14), (17, 21), (18, 22), True),
    ((8, 14), (10, 16), (14, 20), (16, 22), True),
    ((11, 19), (14, 20), (14, 20), (17, 21), False),
    ((6, 12), (7, 13), (14, 20), (15, 21), True),
    ((4, 8), (6, 10), (12, 18), (14, 20), True),
    ((0, 0), (2, 4), (10, 16), (12, 20), False),
    ((6, 12), (8, 14), (10, 16), (12, 18), False),
    ((2, 4), (3, 7), (10, 16), (11, 19), True),
    ((6, 10), (6, 12), (10, 16), (10, 18), False),
    # Right column (lines 442-462)
    ((2, 4), (4, 6), (8, 14), (10, 16), False),
    ((6, 10), (6, 12), (10, 14), (10, 16), True),
    ((4, 8), (5, 9), (9, 15), (10, 16), False),
    ((6, 12), (7, 13), (8, 14), (9, 15), True),
    ((0, 2), (2, 4), (6, 12), (8, 14), True),
    ((2, 6), (4, 8), (6, 12), (8, 14), True),
    ((6, 10), (6, 12), (8, 12), (8, 14), True),
    ((5, 9), (6, 10), (7, 13), (8, 14), True),
    ((0, 0), (0, 2), (6, 10), (6, 12), False),
    ((2, 4), (2, 6), (6, 10), (6, 12), False),
    ((4, 6), (4, 8), (6, 10), (6, 12), True),
    ((4, 8), (4, 10), (6, 10), (6, 12), True),
    ((1, 3), (2, 4), (5, 9), (6, 10), True),
    ((3, 7), (4, 8), (5, 9), (6, 10), True),
    ((0, 0), (1, 1), (4, 8), (5, 9), True),
    ((2, 4), (3, 5), (4, 8), (5, 9), True),
    ((0, 0), (1, 3), (3, 5), (4, 8), False),
    ((1, 2), (2, 4), (3, 6), (4, 8), True),
    ((1, 1), (2, 4), (2, 4), (3, 7), False),
    ((0, 0), (1, 2), (2, 4), (3, 6), True),
    ((0, 0), (1, 2), (1, 2), (2, 4), False),
]


def eval_lin(p: Tuple[int, int], x0: int, x1: int) -> int:
    return p[0] * x0 + p[1] * x1


def verify_o9_41176_continuous_pseudogroup() -> Dict[str, object]:
    assert len(F0_PAIRINGS) == 42
    for a, b, c, d, _ in F0_PAIRINGS:
        # Polynomial pairing width identity b - a == d - c
        assert b[0] - a[0] == d[0] - c[0]
        assert b[1] - a[1] == d[1] - c[1]
        assert 0 <= a[0] <= b[0] <= 20 and 0 <= a[1] <= b[1] <= 22
        assert 0 <= c[0] <= d[0] <= 20 and 0 <= c[1] <= d[1] <= 22

    # Check exact Union-Find orbits on ALL 144 surfaces x0*N8 + x1*N10 for 1 <= x0, x1 <= 12
    surfaces_checked = 0
    for x0 in range(1, 13):
        for x1 in range(1, 13):
            N = 20 * x0 + 22 * x1
            disc = [
                (
                    eval_lin(a, x0, x1) + 1,
                    eval_lin(b, x0, x1),
                    eval_lin(c, x0, x1) + 1,
                    eval_lin(d, x0, x1),
                    pres,
                )
                for a, b, c, d, pres in F0_PAIRINGS
            ]
            orb = discrete_pseudogroup_orbits(N, disc)
            assert orb == math.gcd(x0, x1), f"Mismatch at ({x0},{x1}): {orb}"
            surfaces_checked += 1

    # Verify Table f0_simplified (lines 476-538) across all 8 Farey sectors X_1 .. X_8!
    # Cones in Algorithm simplify_further spanned by consecutive rays with det = +-1:
    # X1: (1,3) & (0,1); X2: (1,2) & (1,3); X3: (2,3) & (1,2); X4: (1,1) & (2,3);
    # X5: (3,2) & (1,1); X6: (2,1) & (3,2); X7: (3,1) & (2,1); X8: (1,0) & (3,1).
    sector_defs = [
        ("X1", ((1, 3), (0, 1)), (2, 1), [((0, 1), (1, 1), (1, 1), (2, 1), False), ((0, 0), (0, 1), (2, 0), (2, 1), True), ((0, 0), (1, 0), (1, 0), (2, 0), False)]),
        ("X2", ((1, 3), (1, 2)), (2, 2), [((0, 0), (1, 1), (1, 1), (2, 2), False), ((0, 2), (1, 2), (1, 2), (2, 2), False), ((0, 0), (0, 1), (0, 1), (0, 2), False)]),
        ("X3", ((1, 2), (2, 3)), (2, 2), [((0, 0), (1, 1), (1, 1), (2, 2), False), ((2, 0), (2, 1), (2, 1), (2, 2), False), ((0, 0), (1, 0), (1, 0), (2, 0), False)]),
        ("X4", ((2, 3), (1, 1)), (1, 3), [((0, 0), (1, 1), (0, 2), (1, 3), True), ((1, 1), (1, 2), (1, 2), (1, 3), False), ((0, 0), (0, 1), (0, 1), (0, 2), False)]),
        ("X5", ((1, 1), (3, 2)), (3, 1), [((0, 0), (1, 1), (2, 0), (3, 1), True), ((1, 1), (2, 1), (2, 1), (3, 1), False), ((0, 0), (1, 0), (1, 0), (2, 0), False)]),
        ("X6", ((3, 2), (2, 1)), (2, 2), [((0, 0), (1, 1), (1, 1), (2, 2), False), ((0, 2), (1, 2), (1, 2), (2, 2), False), ((0, 0), (0, 1), (0, 1), (0, 2), False)]),
        ("X7", ((2, 1), (3, 1)), (2, 2), [((0, 0), (1, 1), (1, 1), (2, 2), False), ((2, 0), (2, 1), (2, 1), (2, 2), False), ((0, 0), (1, 0), (1, 0), (2, 0), False)]),
        ("X8", ((3, 1), (1, 0)), (1, 3), [((0, 0), (1, 1), (0, 2), (1, 3), True), ((1, 1), (1, 2), (1, 2), (1, 3), False), ((0, 0), (0, 1), (0, 1), (0, 2), False)]),
    ]
    sector_points_checked = 0
    for name, (r0, r1), N_poly, pg_list in sector_defs:
        det = r0[0] * r1[1] - r0[1] * r1[0]
        assert abs(det) == 1, f"Non-unimodular basis in {name}"
        for t0 in range(1, 6):
            for t1 in range(1, 6):
                x0 = t0 * r0[0] + t1 * r1[0]
                x1 = t0 * r0[1] + t1 * r1[1]
                assert math.gcd(x0, x1) == math.gcd(t0, t1)
                N = eval_lin(N_poly, t0, t1)
                disc = [
                    (
                        eval_lin(a, t0, t1) + 1,
                        eval_lin(b, t0, t1),
                        eval_lin(c, t0, t1) + 1,
                        eval_lin(d, t0, t1),
                        pres,
                    )
                    for a, b, c, d, pres in pg_list
                ]
                assert discrete_pseudogroup_orbits(N, disc) == math.gcd(t0, t1)
                sector_points_checked += 1

    return {
        "f0_pairings_count": len(F0_PAIRINGS),
        "f0_surfaces_verified": surfaces_checked,
        "farey_sectors_verified": len(sector_defs),
        "sector_points_verified": sector_points_checked,
    }


# ---------------------------------------------------------------------------
# 3. Theorem main_thorem Census for o9_41176: a_tilde(n) = phi(n) + 1 (n > 1)
# ---------------------------------------------------------------------------
def totient(n: int) -> int:
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def verify_o9_41176_surface_count() -> Dict[str, object]:
    """
    Exact enumeration of connected normal surfaces across F_0, F_1, F_2, F_3, F_4
    of LW_T(o9_41176) sorted by genus g = n + 1 (i.e., Euler characteristic -2n):
      - Vertex surfaces: N0, N8, N10, N11, N13 (genus 2, chi = -2 -> n = 1),
                         N15 (genus 3, chi = -4 -> n = 2).
      - Edge interiors (x0 >= 1, x1 >= 1):
          F0 (N8, N10): chi = -2(x0 + x1), comps = gcd(x0, x1) -> connected iff gcd=1
          F1 (N10, N15): chi = -2(x0 + 2 x1), comps = x1 -> connected iff x1 == 1
          F2 (N13, N15): comps = x0 + x1 >= 2 -> never connected
          F3 (N11, N13): comps = x0 + x1 >= 2 -> never connected
          F4 (N0, N11): comps = x0 + x1 >= 2 -> never connected
    """
    max_n = 25
    counts: Dict[int, int] = {n: 0 for n in range(1, max_n + 1)}

    # 1. Vertex surfaces (each counted once at its n = -chi/2 = genus - 1)
    counts[1] += 5  # N0, N8, N10, N11, N13 (all genus 2)
    counts[2] += 1  # N15 (genus 3)

    # 2. Interiors x0 >= 1, x1 >= 1 of all 5 1D faces:
    for n in range(1, max_n + 1):
        # F0 interior: x0 + x1 = n, x0 >= 1, x1 >= 1, gcd(x0, x1) == 1
        for x0 in range(1, n):
            x1 = n - x0
            if math.gcd(x0, x1) == 1:
                counts[n] += 1
        # F1 interior: x0 + 2*x1 = n, x0 >= 1, x1 == 1
        if n - 2 >= 1:
            counts[n] += 1
        # F2, F3, F4 interiors: x0 >= 1, x1 >= 1 -> x0 + x1 >= 2 -> 0 connected surfaces

    assert counts[1] == 5
    for n in range(2, max_n + 1):
        assert counts[n] == totient(n) + 1, f"Failed at n={n}: got {counts[n]}"

    return {
        "max_n_checked": max_n,
        "a_tilde_1": counts[1],
        "first_10_values": [counts[k] for k in range(1, 11)],
        "matches_totient_plus_1": True,
    }


def main() -> int:
    disc_res = verify_discrete_gcd_lemmas()
    cont_res = verify_o9_41176_continuous_pseudogroup()
    cnt_res = verify_o9_41176_surface_count()

    payload = {
        "arxiv_id": "2612.05005",
        "title": "A Computational Approach to Counting the Number of Components of Surfaces",
        "exact_arithmetic": "pure_stdlib_zero_float",
        "checks": {
            "discrete_gcd_lemmas": disc_res,
            "o9_41176_continuous_pseudogroups": cont_res,
            "o9_41176_connected_surface_counts": cnt_res,
        },
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_surface_components_count.json")
    cert_path.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
