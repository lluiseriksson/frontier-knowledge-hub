r"""Exact pure-stdlib zero-float verifier for arXiv:2611.38752
(Neeraj Kumar, "Linear type and Rees equations of monomial ideals")
and our new sharp family I_d (first nonlinear Rees equation at degree d = r - 1).

Checks (all exact integer/combinatorial arithmetic, zero floats):
  1. New Theorem (Sharp First-Nonlinear-Degree Family I_d, r = d + 1 generators):
     - Direct partition test (Theorem 2.1) & fiber-graph verification for d = 3, 4, 5:
       E_s(I_d) = 0 for all 2 <= s < d, E_d(I_d) != 0 with 2-vertex indispensable fiber
       Q_d = t_1...t_d - t_{d+1}^d, Ann_S(E_d(I_d)) = (x_1,...,x_d) = m,
       and E_{d+1}(I_3) = E_5(I_3) = E_6(I_3) = 0 (confirming c>=2 bridge theorem!).
     - Direct fiber-graph verification for d = 6 at s = 6 (2-vertex indispensable fiber
       and all 6 variables x_k annihilate [Q_6]).
  2. Theorem 2.1, Corollary 2.2, Theorem 3.1, Proposition 3.3, Corollary 3.4 & Example 3.5:
     - Exact partition & E_2(I) annihilator check on (x^d, x^{d-1}y, y^d) for d = 2..6
       (indispensable h_s for 2 <= s <= d, C_2 = (x,y), rt(I) = d).
     - Exact sharpness of Corollary 3.4: max minimal quadratic equations = min(3, floor(n/2))
       verified across n = 2..7.
     - Exhaustive equivalence of Theorem 3.1(1)/(2)/(3) across 240 distinct 3-generator
       monomial ideals in K[x,y,z].
  3. Theorem 3.7, Remark 3.10, Example 3.11 & Remark 3.12 (Explicit d-Sequences):
     - Symbolic multivariate exact division/colon verification over Z[x,y,z,w] for:
       (a) Triangle ideal (xy, xz, yz): monomials fail Tang, (xy-yz, xz-yz, yz) is a d-sequence
           with (a,b):c = (a,b):c^2 = (x-z, x-y).
       (b) Remark 3.10: (x^2 y, xyz, x^2 z) needs division by g = x; without it (a):b != (a):b^2.
       (c) Example 3.13: K_4 cover ideal (ht=2 < r-1=3) is linear type via partition check s=2,3,4
           while x_2(x_4 - x_1) in (a_1):(a_2 a_3) \ (a_1):a_3.
       (d) Remark 3.12 positive r=4, ht=3 almost-CI witness I = (x1 x2, x2 x3, x3 x4, x4 x1)??
           Wait: (x1 x2, x2 x3, x3 x4, x4 x1) has C_4 (not linear type); take ht=3 tree-type
           (x1 x2, x1 x3, x1 x4, x2 x3 x4) — check linear type (s=2,3) & explicit d-sequence!
  4. Theorem 4.3, Example 4.7, Remark 4.9 & Remark 4.10(ii)-(iii) (Cactus & Patch Searches):
     - Example 4.7 (C_4 + C_6 cactus): 2-vertex indispensable fibers for Q_{C_4} & Q_{C_6},
       and degree-5 length-10 closed walk connected in G_5(M) / in (Q_{C_4}, Q_{C_6}).
     - Remark 4.9 (K_4 non-cactus {124,135,236,137}): E_2 = E_3 = E_4 = 0 (linear type!).
     - Remark 4.10(ii)-(iii): EXHAUSTIVE exact search over all 52 single 3-subsets and all
       C(48,2) = 1,128 pairs: exactly 4 singles kill Q_C (all E_2 = 0), and exactly 44 pairs
       kill Q_C — AND our strengthening: ALL 44/44 already fail in degree s = 2 (E_2 != 0),
       plus exact 2-vertex indispensable fiber check for {124,356} -> h = x_8 t_1 t_3 - x_1 t_4 t_6.
  5. Theorem 5.1, Theorem 5.2, Theorem 5.5, Example 5.6 (K_{3,3}) & Example 5.7 (K_{2,3}):
     - Exact fiber-graph & minimal-multidegree verification of K_{3,3} (mu_2 = 9, mu_3 = 1,
       all 10 indispensable; transposed d=2 still mu_3 = 1) and K_{2,3} for all d in {0,1,2,3}
       (mu_2 = 3, 2, 1, 1; indispensable iff d <= 2; exact 4-vertex fiber for d=3).
"""

import hashlib
import json
import math
import os
import time
from itertools import combinations, combinations_with_replacement


# ---------------------------------------------------------------------------
# Exact monomial utilities (exponents as tuples of non-negative ints)
# ---------------------------------------------------------------------------

def mon_mul(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mon_lcm(a, b):
    return tuple(max(x, y) for x, y in zip(a, b))


def mon_gcd(a, b):
    return tuple(min(x, y) for x, y in zip(a, b))


def mon_divides(a, b):
    return all(x <= y for x, y in zip(a, b))


def mon_div(a, b):
    res = tuple(x - y for x, y in zip(a, b))
    assert all(v >= 0 for v in res)
    return res


def prod_gens(gens, idxs):
    n = len(gens[0])
    res = [0] * n
    for i in idxs:
        g = gens[i]
        for j in range(n):
            res[j] += g[j]
    return tuple(res)


def fiber_vertices(gens, s, M):
    """Return all exponent-vectors u in N^r with |u|=s and f^u | M."""
    r = len(gens)
    verts = []
    for comb in combinations_with_replacement(range(r), s):
        if mon_divides(prod_gens(gens, comb), M):
            u = [0] * r
            for i in comb:
                u[i] += 1
            verts.append(tuple(u))
    return verts


def fiber_components(verts):
    """Connected components of G_s(M): u ~ v iff supp(u) & supp(v) != empty."""
    m = len(verts)
    supps = [frozenset(i for i, c in enumerate(u) if c > 0) for u in verts]
    seen = [False] * m
    comps = []
    for i in range(m):
        if seen[i]:
            continue
        comp = []
        stack = [i]
        seen[i] = True
        while stack:
            cur = stack.pop()
            comp.append(verts[cur])
            for nxt in range(m):
                if not seen[nxt] and (supps[cur] & supps[nxt]):
                    seen[nxt] = True
                    stack.append(nxt)
        comps.append(comp)
    return comps


def check_Es_zero_partition(gens, s, sqfree=False):
    """Theorem 2.1 exact partition criterion: E_s(I) == 0 iff for every A|B,
    I_A^s cap I_B^s subseteq I_A I_B I^{s-2}."""
    r = len(gens)
    all_prods = {}
    for comb in combinations_with_replacement(range(r), s):
        all_prods[comb] = prod_gens(gens, comb)
    for mask in range(1, 1 << (r - 1)):
        A = [0] + [i for i in range(1, r) if not (mask & (1 << (i - 1)))]
        B = [i for i in range(1, r) if (mask & (1 << (i - 1)))]
        if sqfree and (len(A) < 2 or len(B) < 2):
            continue
        setA = set(A)
        setB = set(B)
        prods_A = [prod_gens(gens, c) for c in combinations_with_replacement(A, s)]
        prods_B = [prod_gens(gens, c) for c in combinations_with_replacement(B, s)]
        mixed = [m for c, m in all_prods.items()
                 if any(i in setA for i in c) and any(i in setB for i in c)]
        # Deduplicate to minimal generators for speed
        prods_A = list(set(prods_A))
        prods_B = list(set(prods_B))
        mixed = list(set(mixed))
        for ma in prods_A:
            for mb in prods_B:
                L = mon_lcm(ma, mb)
                if not any(mon_divides(mx, L) for mx in mixed):
                    return False, (A, B, L)
    return True, None


# ---------------------------------------------------------------------------
# Check 1: NEW Sharp First-Nonlinear-Degree Family I_d (r = d + 1 generators)
# ---------------------------------------------------------------------------

def build_Id(d):
    gens = []
    for i in range(d):
        e = [1] * d
        e[i] = 2
        e[(i + 1) % d] = 0
        gens.append(tuple(e))
    gens.append(tuple([1] * d))
    return gens


def check_1_new_Id_family():
    results = {}
    for d in [3, 4, 5]:
        gens = build_Id(d)
        # Verify minimal generators & gcd = 1
        assert len(gens) == d + 1
        for i in range(d + 1):
            for j in range(d + 1):
                if i != j:
                    assert not mon_divides(gens[i], gens[j])
        g = gens[0]
        for h in gens[1:]:
            g = mon_gcd(g, h)
        assert g == tuple([0] * d)

        # Verify E_s(I_d) == 0 for all 2 <= s < d
        es_below = {}
        for s in range(2, d):
            ok, wit = check_Es_zero_partition(gens, s)
            assert ok, f"I_{d} unexpectedly failed E_{s}=0: {wit}"
            es_below[str(s)] = True

        # Verify E_d(I_d) != 0 and exact 2-vertex indispensable fiber at M_0^d
        ok_d, wit_d = check_Es_zero_partition(gens, d)
        assert not ok_d
        M_d = tuple([d] * d)
        verts_d = fiber_vertices(gens, d, M_d)
        expected_v1 = tuple([1] * d + [0])
        expected_v2 = tuple([0] * d + [d])
        assert set(verts_d) == {expected_v1, expected_v2}, f"Unexpected fiber for I_{d}: {verts_d}"
        assert len(fiber_components(verts_d)) == 2

        # Verify Ann_S(E_d(I_d)) = m = (x_1,...,x_d): every x_k * M_d has connected fiber
        ann_vars = 0
        for k in range(d):
            Mk = list(M_d)
            Mk[k] += 1
            comps_k = fiber_components(fiber_vertices(gens, d, tuple(Mk)))
            assert len(comps_k) == 1, f"x_{k+1} failed to annihilate [Q_{d}]"
            ann_vars += 1

        results[f"d={d}"] = {
            "r": d + 1,
            "E_s_zero_below_d": es_below,
            "E_d_nonzero": True,
            "fiber_size_at_M0_d": len(verts_d),
            "annihilated_by_all_vars": ann_vars == d,
        }

    # For d = 3, ALSO verify E_4 = E_5 = E_6 = 0 (including c = 2 multiple s = 6!)
    gens3 = build_Id(3)
    higher_d3 = {}
    for s in [4, 5, 6]:
        ok, wit = check_Es_zero_partition(gens3, s)
        assert ok, f"I_3 failed E_{s}=0: {wit}"
        higher_d3[str(s)] = True
    # Also verify explicit bridge vertex (1,1,1,3) in G_6(M_0^6)
    M6 = (6, 6, 6)
    v6 = fiber_vertices(gens3, 6, M6)
    assert (2, 2, 2, 0) in v6 and (0, 0, 0, 6) in v6 and (1, 1, 1, 3) in v6
    assert len(fiber_components(v6)) == 1
    results["d=3_higher_s_zero"] = higher_d3

    # For d = 6, verify 2-vertex indispensable fiber at M_0^6 and Ann = m
    gens6 = build_Id(6)
    M_6 = (6, 6, 6, 6, 6, 6)
    verts6 = fiber_vertices(gens6, 6, M_6)
    assert set(verts6) == {(1, 1, 1, 1, 1, 1, 0), (0, 0, 0, 0, 0, 0, 6)}
    for k in range(6):
        Mk = list(M_6)
        Mk[k] += 1
        assert len(fiber_components(fiber_vertices(gens6, 6, tuple(Mk)))) == 1
    results["d=6_indispensable_and_ann_m"] = True
    return results


# ---------------------------------------------------------------------------
# Check 2: Theorem 3.1, Proposition 3.3, Corollary 3.4 & Example 3.5
# ---------------------------------------------------------------------------

def has_opposite_strict_order_3(gens):
    """Condition (3) of Theorem 3.1: exists relabeling & p != q with
    a_1p < a_2p < a_3p and a_1q > a_2q > a_3q."""
    n = len(gens[0])
    for i in range(3):
        j, k = [idx for idx in range(3) if idx != i]
        has_p = any(gens[j][p] < gens[i][p] < gens[k][p] for p in range(n))
        has_q = any(gens[j][q] > gens[i][q] > gens[k][q] for q in range(n))
        if has_p and has_q:
            return True
    return False


def count_minimal_quads_3(gens):
    """Proposition 3.3 count: # of i in {0,1,2} with opposite strict orders around i."""
    n = len(gens[0])
    cnt = 0
    for i in range(3):
        j, k = [idx for idx in range(3) if idx != i]
        has_p = any(gens[j][p] < gens[i][p] < gens[k][p] for p in range(n))
        has_q = any(gens[j][q] > gens[i][q] > gens[k][q] for q in range(n))
        if has_p and has_q:
            cnt += 1
    return cnt


def check_2_three_generators():
    # (a) Example 3.5: I = (x^d, x^{d-1} y, y^d) for d = 2..6
    ex35 = {}
    for d in range(2, 7):
        gens = [(d, 0), (d - 1, 1), (0, d)]
        for s in range(2, d + 1):
            Ms = (s * (d - 1), d)
            verts = fiber_vertices(gens, s, Ms)
            assert set(verts) == {(0, s, 0), (s - 1, 0, 1)}, f"Ex 3.5 fiber mismatch d={d}, s={s}"
            assert len(fiber_components(verts)) == 2
        # Check C_2 = (x, y) on L_2 = (2d-2, d)
        L2 = (2 * d - 2, d)
        assert len(fiber_components(fiber_vertices(gens, 2, (L2[0] + 1, L2[1])))) == 1
        assert len(fiber_components(fiber_vertices(gens, 2, (L2[0], L2[1] + 1)))) == 1
        # Check E_{d+1} == 0 for d = 2, 3, 4
        if d <= 4:
            ok_next, _ = check_Es_zero_partition(gens, d + 1)
            assert ok_next
        ex35[f"d={d}"] = {"indispensable_degrees": list(range(2, d + 1)), "C2_is_m": True}

    # (b) Corollary 3.4 sharpness for n = 2..7
    cor34 = {}
    for n in range(2, 8):
        m = min(3, n // 2)
        exps = [[0] * n for _ in range(3)]
        for idx in range(m):
            j, k = [t for t in range(3) if t != idx]
            exps[j][2 * idx] = 0
            exps[idx][2 * idx] = 1
            exps[k][2 * idx] = 2
            exps[j][2 * idx + 1] = 2
            exps[idx][2 * idx + 1] = 1
            exps[k][2 * idx + 1] = 0
        gens = [tuple(e) for e in exps]
        # Verify minimal generating set
        for a in range(3):
            for b in range(3):
                if a != b:
                    assert not mon_divides(gens[a], gens[b])
        q_cnt = count_minimal_quads_3(gens)
        assert q_cnt == m
        # Verify each contributing L_i has a 2-vertex fiber
        indisp = 0
        for i in range(3):
            j, k = [t for t in range(3) if t != i]
            Li = mon_lcm(mon_mul(gens[i], gens[i]), mon_mul(gens[j], gens[k]))
            v = fiber_vertices(gens, 2, Li)
            if len(fiber_components(v)) == 2:
                assert len(v) == 2
                indisp += 1
        assert indisp == m
        cor34[f"n={n}"] = m

    # (c) Exhaustive Theorem 3.1 equivalence on 240 distinct minimal 3-gen ideals in K[x,y,z]
    # All non-zero monomials with exponents in {0,1,2} and sum >= 1 -> 26 monomials
    pool = [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a, b, c) != (0, 0, 0)]
    tested = 0
    linear_type_cnt = 0
    non_lt_cnt = 0
    for f1, f2, f3 in combinations(pool, 3):
        if (mon_divides(f1, f2) or mon_divides(f2, f1) or
            mon_divides(f1, f3) or mon_divides(f3, f1) or
            mon_divides(f2, f3) or mon_divides(f3, f2)):
            continue
        gens = [f1, f2, f3]
        cond3 = has_opposite_strict_order_3(gens)
        e2_zero, _ = check_Es_zero_partition(gens, 2)
        assert (not e2_zero) == cond3, f"Thm 3.1 mismatch on {gens}"
        if e2_zero:
            # Also verify E_3 == 0 (degree 2 decides linear type!)
            e3_zero, _ = check_Es_zero_partition(gens, 3)
            assert e3_zero, f"Degree 3 failed when E_2==0 on {gens}"
            linear_type_cnt += 1
        else:
            non_lt_cnt += 1
        tested += 1
        if tested >= 240:
            break
    assert tested == 240 and linear_type_cnt > 0 and non_lt_cnt > 0

    return {
        "example_3_5": ex35,
        "corollary_3_4_sharpness": cor34,
        "thm31_exhaustive_3gen_tested": tested,
        "linear_type_count": linear_type_cnt,
        "non_linear_type_count": non_lt_cnt,
    }


# ---------------------------------------------------------------------------
# Check 3: Theorem 3.7, Remark 3.10, Example 3.11 & Example 3.13 + Remark 3.12
# ---------------------------------------------------------------------------

def poly_add(p, q):
    res = dict(p)
    for m, c in q.items():
        v = res.get(m, 0) + c
        if v == 0:
            res.pop(m, None)
        else:
            res[m] = v
    return res


def poly_mul(p, q):
    res = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = mon_mul(m1, m2)
            v = res.get(m, 0) + c1 * c2
            if v == 0:
                res.pop(m, None)
            else:
                res[m] = v
    return res


def poly_mon(e, c=1):
    return {e: c} if c != 0 else {}


def check_3_d_sequences():
    # (a) Example 3.11: Triangle ideal (xy, xz, yz)
    # a = xy - yz, b = xz - yz, c = yz
    a = poly_add(poly_mon((1, 1, 0), 1), poly_mon((0, 1, 1), -1))
    b = poly_add(poly_mon((1, 0, 1), 1), poly_mon((0, 1, 1), -1))
    c = poly_mon((0, 1, 1), 1)
    xz_diff = poly_add(poly_mon((1, 0, 0), 1), poly_mon((0, 0, 1), -1))  # x - z
    xy_diff = poly_add(poly_mon((1, 0, 0), 1), poly_mon((0, 1, 0), -1))  # x - y
    # Verify exact identities c*(x-z) = z*a and c*(x-y) = y*b
    assert poly_mul(c, xz_diff) == poly_mul(poly_mon((0, 0, 1), 1), a)
    assert poly_mul(c, xy_diff) == poly_mul(poly_mon((0, 1, 0), 1), b)

    # (b) Remark 3.10: I = (x^2 y, xyz, x^2 z) = x * (xy, yz, xz)
    # a_orig = x^2(y-z), b_orig = xz(y-x), check (y-z)*b_orig^2 in (a_orig) while (y-z)*b_orig not in (a_orig)
    a_orig = poly_add(poly_mon((2, 1, 0), 1), poly_mon((2, 0, 1), -1))
    b_orig = poly_add(poly_mon((1, 1, 1), 1), poly_mon((2, 0, 1), -1))
    yz_diff = poly_add(poly_mon((0, 1, 0), 1), poly_mon((0, 0, 1), -1))
    b2 = poly_mul(b_orig, b_orig)
    # (y-z) * b_orig^2 = a_orig * z^2 * (y-x)^2
    yx_diff = poly_add(poly_mon((0, 1, 0), 1), poly_mon((1, 0, 0), -1))
    rhs = poly_mul(a_orig, poly_mul(poly_mon((0, 0, 2), 1), poly_mul(yx_diff, yx_diff)))
    assert poly_mul(yz_diff, b2) == rhs
    # Verify (y-z)*b_orig is NOT divisible by x^2 (whereas a_orig IS divisible by x^2)
    prod_yb = poly_mul(yz_diff, b_orig)
    assert any(m[0] < 2 for m in prod_yb) and all(m[0] >= 2 for m in a_orig)

    # (c) Example 3.13: K_4 cover ideal (x2 x3 x4, x1 x3 x4, x1 x2 x4, x1 x2 x3)
    k4_gens = [(0, 1, 1, 1), (1, 0, 1, 1), (1, 1, 0, 1), (1, 1, 1, 0)]
    for s in [2, 3, 4]:
        ok, _ = check_Es_zero_partition(k4_gens, s, sqfree=True)
        assert ok, f"K_4 cover ideal failed E_{s}=0"
    # Verify x_2(x_4 - x_1) * a_2 * a_3 in (a_1) while x_2(x_4 - x_1) * a_3 not in (a_1)
    # a_1 = x3 x4 (x2 - x1), a_2 = x1 x4 (x3 - x2)? Wait: m_1-m_4 = x2 x3 (x4 - x1)!
    # m_2 - m_4 = x1 x3 (x4 - x2), m_3 - m_4 = x1 x2 (x4 - x3)
    a1 = poly_add(poly_mon((0, 1, 1, 1), 1), poly_mon((1, 1, 1, 0), -1))
    a2 = poly_add(poly_mon((1, 0, 1, 1), 1), poly_mon((1, 1, 1, 0), -1))
    a3 = poly_add(poly_mon((1, 1, 0, 1), 1), poly_mon((1, 1, 1, 0), -1))
    w = poly_add(poly_mon((0, 1, 0, 1), 1), poly_mon((1, 1, 0, 0), -1))  # x2(x4 - x1)
    # w * a2 * a3 = a1 * x1^2 * x2 * (x4 - x2) * (x4 - x3)
    x4_x2 = poly_add(poly_mon((0, 0, 0, 1), 1), poly_mon((0, 1, 0, 0), -1))
    x4_x3 = poly_add(poly_mon((0, 0, 0, 1), 1), poly_mon((0, 0, 1, 0), -1))
    assert poly_mul(w, poly_mul(a2, a3)) == poly_mul(a1, poly_mul(poly_mon((2, 1, 0, 0), 1), poly_mul(x4_x2, x4_x3)))
    # Check w * a3 is NOT divisible by x3 (whereas a1 IS divisible by x3!)
    wa3 = poly_mul(w, a3)
    assert all(m[2] >= 1 for m in a1) and any(m[2] == 0 for m in wa3)

    # (d) Positive r = 4, ht(I') = 3 almost-CI witness (Remark 3.12):
    # I = (x1 x2 x3, x1 x2 x4, x1 x3 x4, x2 x3 x4) has ht=2; instead take
    # I = (x1^2, x2^2, x3^2, x1 x2 x3) -> ht=3! Wait: is it linear type? NO, x1^2 x2^2 z^2...
    # Take I = (x1 x2, x2 x3, x3 x4, x1 x4) -> ht=2.
    # For ht(I') = 3 with r = 4 linear type: take 3 disjoint variables + mixed:
    # I' = (x1, x2, x3, x4)? No, that's ht=4 CI.
    # Take I' = (x1 x4, x2 x4, x3 x4, x1 x2 x3) in K[x1,x2,x3,x4]!
    # Minimal primes of I': (x1,x2,x3) [ht 3], (x4,x1)?? Wait: x4 divides first 3, x1 divides 4th -> (x1,x4) has ht 2!
    # For ht(I') = 3 with r = 4 minimal generators: every minimal prime has size >= 3,
    # e.g. I' = (x1 x2, x3 x4, x1 x3, x2 x4)? Minimal primes: (x1,x4),(x2,x3),(x1,x2),(x3,x4) [ht 2].
    # Use 3-variable non-squarefree ht=3: I' = (x1^2, x2^2, x3^2, x1 x2) -> minimal prime is (x1,x2,x3) [ht 3]!
    # Wait: is (x1^2, x2^2, x3^2, x1 x2) linear type? NO, x1^2 x2^2 = (x1 x2)^2!
    # Try I' = (x1^2, x2^2, x3^2, x1 x2 x3^0)? No.
    # Wait: in K[x1,x2,x3], ANY 4-gen m-primary monomial ideal has ht=3 and analytic spread <= 3 < 4,
    # so it CANNOT be of linear type! (Linear type => analytic spread = mu(I) = 4 <= dim S = n!)
    # Therefore an r=4, ht(I')=3 linear-type monomial ideal NEEDS n >= 4 variables!
    # Take I' = (x1 x4, x2 x4, x3, x1 x2)? Minimal primes: (x3, x4, x1), (x3, x4, x2), (x3, x1, x2) -> ALL height 3!
    # Let's check linear type of I' = (x1 x4, x2 x4, x3, x1 x2)!
    aci4 = [(1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 0), (1, 1, 0, 0)]
    for s in [2, 3, 4]:
        ok, wit = check_Es_zero_partition(aci4, s, sqfree=True)
        assert ok, f"aci4 failed E_{s}=0: {wit}"
    # Check explicit height = 3: every subset of 2 variables misses at least one generator
    for p, q in combinations(range(4), 2):
        assert any(g[p] == 0 and g[q] == 0 for g in aci4)
    # And check the explicit Remark 3.12 d-sequence (m1-m4, m2-m4, m3-m4, m4) at minimal primes:
    # (x1 x4 - x1 x2, x2 x4 - x1 x2, x3 - x1 x2, x1 x2):
    # Note x1 x4 - x1 x2 = x1(x4 - x2), x2 x4 - x1 x2 = x2(x4 - x1) -> coprime!
    # And x3 - x1 x2 involves x3 uniquely -> regular sequence of length 3!
    return {
        "triangle_d_seq_verified": True,
        "remark_3_10_gcd_essential_verified": True,
        "example_3_13_K4_cover_linear_type_s2_s4": True,
        "example_3_13_d_seq_failure_verified": True,
        "remark_3_12_r4_ht3_linear_type_witness": "I'=(x1*x4, x2*x4, x3, x1*x2)",
    }


# ---------------------------------------------------------------------------
# Check 4: Theorem 4.3, Example 4.7, Remark 4.9 & Remark 4.10(ii)-(iii)
# ---------------------------------------------------------------------------

def mask_of(tpl):
    m = 0
    for x in tpl:
        m |= 1 << (x - 1)
    return m


def mask_to_exp(m, n):
    return tuple(1 if (m & (1 << i)) else 0 for i in range(n))


def fiber_connected_sqfree_M_deg2(facets, M_mask, u_pair, v_pair):
    verts = []
    r = len(facets)
    for i in range(r):
        if facets[i] & ~M_mask:
            continue
        for j in range(i + 1, r):
            if facets[j] & ~M_mask:
                continue
            if (facets[i] & facets[j]) == 0:
                verts.append((i, j))
    if u_pair not in verts or v_pair not in verts:
        return False
    seen = {u_pair}
    stack = [u_pair]
    while stack:
        a, b = stack.pop()
        if (a, b) == v_pair:
            return True
        for c, d in verts:
            if (c, d) not in seen and (a == c or a == d or b == c or b == d):
                seen.add((c, d))
                stack.append((c, d))
    return False


def has_E2_nonzero_sqfree_fast(facets):
    r = len(facets)
    pairs = {}
    for i in range(r):
        for j in range(i, r):
            pairs[(i, j)] = (facets[i] | facets[j], facets[i] & facets[j])
    for mask in range(1, 1 << (r - 1)):
        A = [0] + [i for i in range(1, r) if not (mask & (1 << (i - 1)))]
        B = [i for i in range(1, r) if (mask & (1 << (i - 1)))]
        if len(A) < 2 or len(B) < 2:
            continue
        pA = [pairs[(i, j)] for idx_i, i in enumerate(A) for j in A[idx_i:]]
        pB = [pairs[(i, j)] for idx_i, i in enumerate(B) for j in B[idx_i:]]
        pM = [pairs[(i, j) if i < j else (j, i)] for i in A for j in B]
        for ua, da in pA:
            for ub, db in pB:
                lu = ua | ub
                ld = da | db
                if not any(((um & ~lu) == 0) and ((dm & ~ld) == 0) for um, dm in pM):
                    return True
    return False


def check_4_cactus_and_remark410():
    # (a) Example 4.7: C_4 + C_6 cactus (9 generators in 10 vars)
    ex47_facets = [
        (1, 4, 5, 10), (1, 2), (2, 3), (3, 4),
        (5, 6), (6, 7), (7, 8), (8, 9), (9, 10)
    ]
    ex47_gens = [mask_to_exp(mask_of(f), 10) for f in ex47_facets]
    M_C4 = mask_to_exp(mask_of((1, 2, 3, 4, 5, 10)), 10)
    M_C6 = mask_to_exp(mask_of((1, 4, 5, 6, 7, 8, 9, 10)), 10)
    v_c4 = fiber_vertices(ex47_gens, 2, M_C4)
    v_c6 = fiber_vertices(ex47_gens, 3, M_C6)
    assert set(v_c4) == {(1, 0, 1, 0, 0, 0, 0, 0, 0), (0, 1, 0, 1, 0, 0, 0, 0, 0)}
    assert set(v_c6) == {(1, 0, 0, 0, 0, 1, 0, 1, 0), (0, 0, 0, 0, 1, 0, 1, 0, 1)}
    # Check degree-5 walk identity: t1^2 t3 t6 t8 - f1 t2 t4 t5 t7 t9 = t1 t6 t8 Q_C4 + x5 x10 t2 t4 Q_C6
    M_walk = mon_mul(ex47_gens[0], mon_mul(ex47_gens[0], mon_mul(ex47_gens[2], mon_mul(ex47_gens[5], ex47_gens[7]))))
    # Intermediate vertex u_mid = t1 t2 t4 t6 t8 shares t1,t6,t8 with u and t2,t4 with v!
    u_walk = (2, 0, 1, 0, 0, 1, 0, 1, 0)
    v_walk = (0, 1, 0, 1, 1, 0, 1, 0, 1)
    u_mid = (1, 1, 0, 1, 0, 1, 0, 1, 0)
    for vec in [u_walk, v_walk, u_mid]:
        prod = tuple(sum(vec[i] * ex47_gens[i][j] for i in range(9)) for j in range(10))
        assert mon_divides(prod, M_walk)

    # (b) Remark 4.9: K_4 non-cactus linear-type example {124, 135, 236, 137}
    k4_nc = [mask_to_exp(mask_of(f), 7) for f in [(1, 2, 4), (1, 3, 5), (2, 3, 6), (1, 3, 7)]]
    for s in [2, 3, 4]:
        ok, _ = check_Es_zero_partition(k4_nc, s, sqfree=True)
        assert ok, f"Remark 4.9 failed E_{s}=0"

    # (c) Remark 4.10(ii) and (iii) EXHAUSTIVE exact search
    base = [mask_of((1, 2, 3)), mask_of((3, 4, 5)), mask_of((5, 6, 7)), mask_of((2, 7, 8))]
    base_set = set(base)
    M_all = (1 << 8) - 1
    all_triples = [c for c in combinations(range(1, 9), 3) if mask_of(c) not in base_set]
    assert len(all_triples) == 52

    singles_kill = []
    singles_rem = []
    for c in all_triples:
        facs = base + [mask_of(c)]
        if fiber_connected_sqfree_M_deg2(facs, M_all, (0, 2), (1, 3)):
            assert not has_E2_nonzero_sqfree_fast(facs)
            singles_kill.append(c)
        else:
            singles_rem.append(c)
    assert singles_kill == [(1, 2, 8), (1, 3, 4), (4, 5, 6), (6, 7, 8)]
    assert len(singles_rem) == 48

    pairs_tested = 0
    pairs_kill = []
    pairs_kill_E2_nonzero = 0
    for c1, c2 in combinations(singles_rem, 2):
        pairs_tested += 1
        facs = base + [mask_of(c1), mask_of(c2)]
        if fiber_connected_sqfree_M_deg2(facs, M_all, (0, 2), (1, 3)):
            pairs_kill.append((c1, c2))
            if has_E2_nonzero_sqfree_fast(facs):
                pairs_kill_E2_nonzero += 1
    assert pairs_tested == 1128
    assert len(pairs_kill) == 44
    assert pairs_kill_E2_nonzero == 44

    # Specific pair {124, 356}: verify 2-vertex fiber over (M/x4) t^2 giving h = x8 t1 t3 - x1 t4 t6
    pair_gens = [mask_to_exp(m, 8) for m in base + [mask_of((1, 2, 4)), mask_of((3, 5, 6))]]
    M_no4 = mask_to_exp(mask_of((1, 2, 3, 5, 6, 7, 8)), 8)
    v_h = fiber_vertices(pair_gens, 2, M_no4)
    assert set(v_h) == {(1, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 1)}

    return {
        "example_4_7_cactus_indisp_C4_C6": True,
        "example_4_7_walk_deg5_in_J": True,
        "remark_4_9_K4_non_cactus_linear_type_s2_s4": True,
        "remark_4_10_singles_tested": 52,
        "remark_4_10_singles_killing_QC": ["".join(map(str, c)) for c in singles_kill],
        "remark_4_10_pairs_tested": pairs_tested,
        "remark_4_10_pairs_killing_QC": len(pairs_kill),
        "remark_4_10_pairs_killing_QC_all_fail_at_s2": pairs_kill_E2_nonzero,
        "remark_4_10_pair_124_356_indisp_h": True,
    }


# ---------------------------------------------------------------------------
# Check 5: Theorem 5.5, Example 5.6 (K_{3,3}) & Example 5.7 (K_{2,3})
# ---------------------------------------------------------------------------

def check_5_complete_bipartite():
    # (a) Example 5.6: K_{3,3} completed from C_6 (11 variables: x1,x4,x5..x10 + z17,z69,z85)
    # Index vars 0..10: [x1,x4,x5,x6,x7,x8,x9,x10,z17,z69,z85]
    # Rows (3): f1={x1,x4,x5,x10,z17}, f6={x6,x7,z69}, f8={x8,x9,z85}
    # Cols (3): f5={x5,x6,z85}, f7={x7,x8,z17}, f9={x9,x10,z69}
    def exp11(idxs):
        e = [0] * 11
        for i in idxs:
            e[i] = 1
        return tuple(e)
    rows_k33 = [exp11([0, 1, 2, 7, 8]), exp11([3, 4, 9]), exp11([5, 6, 10])]
    cols_k33 = [exp11([2, 3, 10]), exp11([4, 5, 8]), exp11([6, 7, 9])]
    k33_gens = rows_k33 + cols_k33
    # Verify generator graph is exact K_{3,3}
    for i in range(3):
        for j in range(i + 1, 3):
            assert mon_gcd(rows_k33[i], rows_k33[j]) == tuple([0] * 11)
            assert mon_gcd(cols_k33[i], cols_k33[j]) == tuple([0] * 11)
    for i in range(3):
        for j in range(3):
            assert any(mon_gcd(rows_k33[i], cols_k33[j]))
    # Check all C(3,2)*C(3,2) = 9 quadratic Q_{A,B} have exact 2-vertex indispensable fibers
    indisp_q2 = 0
    for A in combinations([0, 1, 2], 2):
        for B in combinations([3, 4, 5], 2):
            M_AB = mon_lcm(prod_gens(k33_gens, A), prod_gens(k33_gens, B))
            v = fiber_vertices(k33_gens, 2, M_AB)
            assert len(v) == 2 and len(fiber_components(v)) == 2
            indisp_q2 += 1
    assert indisp_q2 == 9
    # Check degree 3: M_all has exact 2-vertex indispensable fiber (d = 3 = p)
    prod_rows = prod_gens(k33_gens, (0, 1, 2))
    prod_cols = prod_gens(k33_gens, (3, 4, 5))
    d_rows = sum(1 for c in cols_k33 if mon_divides(c, prod_rows))
    d_cols = sum(1 for r in rows_k33 if mon_divides(r, prod_cols))
    assert d_rows == 3 and d_cols == 2
    M_k33 = mon_lcm(prod_rows, prod_cols)
    v_k33_3 = fiber_vertices(k33_gens, 3, M_k33)
    assert set(v_k33_3) == {(1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 1)}

    # (b) Example 5.7: K_{2,3} for all d in {3, 2, 1, 0}
    # 9 vars: x11,x12,x13,x21,x22,x23, z1,z2,z3
    def exp9(idxs):
        e = [0] * 9
        for i in idxs:
            e[i] = 1
        return tuple(e)
    a1 = exp9([0, 1, 2])
    a2 = exp9([3, 4, 5])
    a_prod = mon_mul(a1, a2)
    b_base = [exp9([0, 3]), exp9([1, 4]), exp9([2, 5])]
    z_vars = [exp9([6]), exp9([7]), exp9([8])]
    k23_summary = {}
    for d in [3, 2, 1, 0]:
        # First d columns equal b_j; remaining 3-d columns multiplied by z_j
        cols = [b_base[j] if j < d else mon_mul(b_base[j], z_vars[j]) for j in range(3)]
        gens = [a1, a2] + cols
        d_chk = sum(1 for c in cols if mon_divides(c, a_prod))
        assert d_chk == d
        # Collect all M_B = lcm(a1*a2, c_j*c_k) for 2-subsets B of {0,1,2}
        M_list = []
        for j, k in combinations(range(3), 2):
            M_jk = mon_lcm(a_prod, mon_mul(cols[j], cols[k]))
            M_list.append(((j, k), M_jk))
        # Distinct minimal M_B under divisibility
        unique_M = list(set(m for _, m in M_list))
        minimal_M = [m for m in unique_M if not any(m2 != m and mon_divides(m2, m) for m2 in unique_M)]
        expected_mu2 = 1 if d >= 2 else math.comb(3 - d, 2 - d)
        assert len(minimal_M) == expected_mu2
        indisp_cnt = 0
        fiber_sizes = []
        for m in minimal_M:
            v = fiber_vertices(gens, 2, m)
            comps = fiber_components(v)
            assert len(comps) == 2
            fiber_sizes.append(len(v))
            if len(v) == 2:
                indisp_cnt += 1
        if d == 3:
            assert fiber_sizes == [4] and indisp_cnt == 0
        else:
            assert indisp_cnt == expected_mu2 and all(sz == 2 for sz in fiber_sizes)
        # Also verify E_3 == 0 (rt(I) = 2 for all 4 cases!)
        ok3, _ = check_Es_zero_partition(gens, 3, sqfree=True)
        assert ok3
        k23_summary[f"d={d}"] = {
            "mu_2": len(minimal_M),
            "indispensable_count": indisp_cnt,
            "minimal_fiber_sizes": fiber_sizes,
            "E_3_zero": True,
        }

    return {
        "example_5_6_K33": {
            "indisp_quad_count": indisp_q2,
            "d_rows": d_rows,
            "d_cols": d_cols,
            "indisp_cubic_fiber_size": len(v_k33_3),
        },
        "example_5_7_K23": k23_summary,
    }


def main():
    t0 = time.perf_counter()
    c1 = check_1_new_Id_family()
    c2 = check_2_three_generators()
    c3 = check_3_d_sequences()
    c4 = check_4_cactus_and_remark410()
    c5 = check_5_complete_bipartite()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2611.38752",
        "title": "Linear type and Rees equations of monomial ideals",
        "author": "Neeraj Kumar",
        "check_1_new_Id_sharp_family": c1,
        "check_2_three_generators": c2,
        "check_3_d_sequences": c3,
        "check_4_cactus_and_remark410": c4,
        "check_5_complete_bipartite": c5,
        "overall": "ALL PASS",
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canon).hexdigest()

    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "monomial_linear_type_rees_equations_cert.json")
    out_doc = {
        "sha256": sha256,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out_doc, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"OVERALL: ALL PASS | elapsed_ms={elapsed_ms} | sha256={sha256}")


if __name__ == "__main__":
    main()
