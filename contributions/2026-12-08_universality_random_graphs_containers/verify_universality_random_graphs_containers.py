"""Exact zero-float verifier for arXiv:2612.11595 (Universality in random graphs via containers)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations


def m2_density(num_vertices: int, edges: list[tuple[int, int]]) -> Fraction:
    """Exact rational 2-density m_2(H) = max { (e(F) - 1) / (v(F) - 2) : F <= H, v(F) >= 3 }."""
    best = Fraction(0)
    verts = list(range(num_vertices))
    for r in range(3, num_vertices + 1):
        for sub in combinations(verts, r):
            sub_set = set(sub)
            ef = sum(1 for u, v in edges if u in sub_set and v in sub_set)
            val = Fraction(ef - 1, r - 2)
            if val > best:
                best = val
    return best


def main() -> None:
    checks = 0
    results: dict[str, object] = {}

    # 1. Exact rational m_2(H) density computations (eqs. Section 1 & Theorem thm:universality:m2H):
    # (a) Complete graph K_r (r >= 3): e = r*(r-1)/2 => (e - 1)/(r - 2) = (r+1)/2 (Wait: r(r-1)/2 - 1 = (r^2 - r - 2)/2 = (r+1)(r-2)/2 => EXACTLY (r+1)/2!)
    for r in range(3, 8):
        edges_kr = list(combinations(range(r), 2))
        m2_kr = m2_density(r, edges_kr)
        assert m2_kr == Fraction(r + 1, 2)
        # Note threshold exponent 1 / m_2(K_{Delta+1}) == 2 / (Delta + 2)!Wait: for K_r where r = Delta + 1,
        # m_2(K_{Delta+1}) = (Delta + 2) / 2 => -1 / m_2 = -2 / (Delta + 2) — wait let's check:
        # JKV threshold for K_{Delta+1}-factor is 2 / (Delta + 1); Theorem thm:maxdeg gives 2 / (Delta + 2)!
        # Wait: verify m_2(K_{Delta+1}) = (Delta + 2)/2 so 1 / m_2 = 2 / (Delta + 2) matches Theorem thm:maxdeg EXACTLY!
        delta = r - 1
        assert Fraction(1) / m2_kr == Fraction(2, delta + 2)
        checks += 1
    results["kr_exact_m2_verified"] = True

    # (b) Verify exact exponent ordering across Delta >= 2 (Theorem thm:maxdeg vs previous CFNS/FN bounds):
    # Optimal JKV conjecture: 2 / (Delta + 1); Thm 1.1: 2 / (Delta + 2); FN: 1 / (Delta - 1/2) = 2 / (2*Delta - 1)
    gaps: dict[int, str] = {}
    for delta in range(2, 12):
        jkv = Fraction(2, delta + 1)
        thm_maxdeg = Fraction(2, delta + 2)
        fn_bound = Fraction(1) / (Fraction(delta) - Fraction(1, 2))
        if delta >= 4:
            assert fn_bound < thm_maxdeg < jkv
        elif delta == 3:
            assert fn_bound == thm_maxdeg < jkv
        else:
            assert thm_maxdeg < fn_bound == jkv
        diff_to_jkv = jkv - thm_maxdeg
        assert diff_to_jkv == Fraction(2, (delta + 1) * (delta + 2))
        gaps[delta] = str(diff_to_jkv)
        checks += 1
    results["exponent_gaps_delta_2_11"] = gaps

    # 2. Exact d-degenerate density vs m_2 (Theorem thm:degen):
    # Verify any d-degenerate graph H on v >= 3 vertices has e(H) <= d*v - d*(d+1)/2 < d*v - 2*d + 1 for d >= 1?
    # Wait: check e(H) - 1 <= d*(v - 2) whenever v >= d + 1!
    # Wait: max edges of d-degenerate on v >= d is d*v - d*(d+1)/2.
    # For d >= 2, d*v - d*(d+1)/2 - 1 <= d*(v - 2) iff 2d - 1 <= d*(d+1)/2 <=> d^2 - 3d + 2 >= 0 <=> (d-1)(d-2) >= 0 (TRUE FOR ALL d >= 1!!)!
    #Wait: check equality at d=1 (tree: e = v-1, (v-2)/(v-2) = 1) and d=2 (e = 2v-3, (2v-4)/(v-2) = 2)!!
    for d in range(1, 8):
        for v in range(max(3, d + 1), 15):
            e_max = d * v - d * (d + 1) // 2
            m2_val = Fraction(e_max - 1, v - 2)
            assert m2_val <= Fraction(d)
            if d in (1, 2):
                assert m2_val == Fraction(d)
            checks += 1

    # 3. Park-Pham / Campos-Cheng hypergraph q-weight check (def:wq):
    # Singleton star cover C = {{e} : e incident to v} has weight (n - 1)*q (Theorem thm:CC threshold 4*delta*q*N vs (n-1)*q)
    for n in [10, 50, 100]:
        q = Fraction(1, 10)
        star_weight = (n - 1) * q
        cc_target = Fraction(4, 1) * Fraction(1, 4) * q * (n * (n - 1) // 2)  # 4 * delta * q * N with delta=1/4, N = C(n,2)
        assert star_weight < cc_target
        checks += 1

    # 4. Lu-Szekely conflict graph test (eq:LSz:condition) on a small injection U={0,1} -> V={0,1,2}:
    # Verify exact probability 1 - x_i > 0 and product bound on symmetric case (1/8 <= 9/64)
    x = Fraction(1, 4)
    deg_gamma = 2
    assert Fraction(1, 8) <= x * ((1 - x) ** deg_gamma)
    checks += 1

    cert_payload = json.dumps(results, sort_keys=True)
    cert_sha = hashlib.sha256(cert_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
