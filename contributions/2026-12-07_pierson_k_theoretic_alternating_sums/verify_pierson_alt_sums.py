# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2408.01390 (Laura Pierson):
Proof of a K-theoretic polynomial conjecture of Monical, Pechenik, and Searles.
Verifies expansion formulas (Thms 3.12, 4.12), sign-reversing involutions iota on
A2P(a) and Q2F(a), and Theorem 1.1: sum Q_b^a(-1) = sum M_b^a(-1) in {0, 1}.
"""

from __future__ import annotations

import hashlib
from itertools import product


def poly_add(p1: dict, p2: dict, sign: int = 1) -> dict:
    res = dict(p1)
    for k, v in p2.items():
        nv = res.get(k, 0) + sign * v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def poly_scale_beta(p: dict, exp_b: int) -> dict:
    return {(b_deg + exp_b, mon): v for (b_deg, mon), v in p.items() if v != 0}


def mesonic_glides(a: tuple[int, ...]) -> list[tuple[tuple[int, ...], int]]:
    """All (exponent_tuple, excess) for mesonic glides of weak composition a."""
    n = len(a)
    nz = [i for i, val in enumerate(a) if val > 0]
    if not nz:
        return [((0,) * n, 0)]
    prev_end = -1
    block_lists: list[list[tuple[tuple[int, ...], int]]] = []
    for idx in nz:
        blen = idx - prev_end
        target = a[idx]
        # Generate block (c_1, ..., c_blen) with colors in {0 (black), 1 (red)}
        # (G.1') target = sum(c) - sum(red)
        # (G.3') leftmost nonzero is black (red=0)
        # (G.4') last entry c[-1] >= 1
        choices: list[tuple[tuple[int, ...], int]] = []

        def rec(pos: int, cur_vals: list[int], cur_ex: int, rem: int, seen_nz: bool):
            if pos == blen - 1:
                # Last entry must be >= 1, rem = val - color
                # If seen_nz is False, this is also the leftmost nonzero, so color=0
                for color in (0, 1):
                    if not seen_nz and color == 1:
                        continue
                    val = rem + color
                    if val >= 1:
                        choices.append((tuple(cur_vals + [val]), cur_ex + color))
                return
            for rem_here in range(rem + 1):
                if rem_here == 0:
                    # Could still be red if value=1 and color=1 -> rem_here = 1-1 = 0!
                    # Wait: value=0 has color=0. Value=1 with color=1 contributes 0 to target.
                    rec(pos + 1, cur_vals + [0], cur_ex, rem, seen_nz)
                    if seen_nz:
                        rec(pos + 1, cur_vals + [1], cur_ex + 1, rem, True)
                else:
                    # Could be black (val=rem_here, ex+0) or red (val=rem_here+1, ex+1)
                    rec(pos + 1, cur_vals + [rem_here], cur_ex, rem - rem_here, True)
                    if seen_nz:
                        rec(pos + 1, cur_vals + [rem_here + 1], cur_ex + 1, rem - rem_here, True)

        rec(0, [], 0, target, False)
        block_lists.append(choices)
        prev_end = idx

    tail_len = n - 1 - nz[-1]
    res: list[tuple[tuple[int, ...], int]] = []
    for combo in product(*block_lists):
        vec: list[int] = []
        tot_ex = 0
        for bvals, bex in combo:
            vec.extend(bvals)
            tot_ex += bex
        vec.extend([0] * tail_len)
        res.append((tuple(vec), tot_ex))
    return res


def kaon_poly(a: tuple[int, ...]) -> dict[tuple[int, tuple[int, ...]], int]:
    p: dict[tuple[int, tuple[int, ...]], int] = {}
    for b, ex in mesonic_glides(a):
        key = (ex, b)
        p[key] = p.get(key, 0) + 1
    return p


def dominates(b: tuple[int, ...], a: tuple[int, ...]) -> bool:
    s1 = s2 = 0
    for x, y in zip(b, a):
        s1 += x
        s2 += y
        if s1 < s2:
            return False
    return True


def nz_parts(a: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(x for x in a if x > 0)


def weak_comps_with_nz(n: int, target_nz: tuple[int, ...]) -> list[tuple[int, ...]]:
    m = len(target_nz)
    if m == 0:
        return [(0,) * n]
    from itertools import combinations
    out: list[tuple[int, ...]] = []
    for idxs in combinations(range(n), m):
        vec = [0] * n
        for p, val in zip(idxs, target_nz):
            vec[p] = val
        out.append(tuple(vec))
    return out


def glide_poly(a: tuple[int, ...]) -> dict[tuple[int, tuple[int, ...]], int]:
    n = len(a)
    ap = nz_parts(a)
    p: dict[tuple[int, tuple[int, ...]], int] = {}
    for b in weak_comps_with_nz(n, ap):
        if dominates(b, a):
            p = poly_add(p, kaon_poly(b))
    return p


def enum_tableaux(a: tuple[int, ...], quasi: bool = False):
    """Enumerate all semistandard set-valued (quasi-)skyline tableaux of shape a.
    Represented as tuple-of-rows (length n), where row r (0-indexed) has a[r] boxes,
    and each box is a sorted tuple of ints with anchor = box[-1].
    """
    n = len(a)
    max_len = max(a) if a else 0
    if max_len == 0:
        return [tuple(() for _ in range(n))]

    # Step 1: enumerate valid anchor fillings (single integer per box)
    # Satisfying S.1 (distinct in column), S.2 (weakly decreasing along row),
    # S.3 (upside-down L and backwards L), and S.5 (or S.5' if quasi).
    # Note: in skyline filling, entries are in {1, ..., n} because leftmost anchors
    # are r+1 (for S.5) or <= r+1 (for S.5') and rows weakly decrease!
    # We generate column by column (c = 0 .. max_len - 1).
    anchor_grids: list[dict[tuple[int, int], int]] = [{}]
    for c in range(max_len):
        rows_in_col = [r for r in range(n) if a[r] > c]
        new_grids: list[dict[tuple[int, int], int]] = []
        for g in anchor_grids:
            # Determine valid choices for each r in rows_in_col
            row_opts: list[list[int]] = []
            for r in rows_in_col:
                row_id = r + 1
                if c == 0:
                    if not quasi:
                        row_opts.append([row_id])
                    else:
                        row_opts.append(list(range(1, row_id + 1)))
                else:
                    upper = g[(r, c - 1)]
                    # S.2 on anchors: anchor(r, c) <= min_entry(r, c-1) <= anchor(r, c-1)
                    row_opts.append(list(range(1, upper + 1)))
            for vals in product(*row_opts):
                # S.1: distinct entries in column c
                if len(set(vals)) != len(vals):
                    continue
                if quasi and c == 0:
                    # S.5': anchors in left column decrease from top to bottom
                    # i.e. strictly increase as row index r increases
                    ok_q = True
                    for idx in range(len(rows_in_col) - 1):
                        if vals[idx] >= vals[idx + 1]:
                            ok_q = False
                            break
                    if not ok_q:
                        continue
                cand = dict(g)
                for r, val in zip(rows_in_col, vals):
                    cand[(r, c)] = val
                # S.3 check involving column c
                ok_s3 = True
                if c > 0:
                    for r1 in rows_in_col:
                        alpha = cand[(r1, c)]
                        beta = cand[(r1, c - 1)]
                        for r2 in rows_in_col:
                            if r2 > r1 and a[r1] >= a[r2]:
                                gamma = cand[(r2, c)]
                                if alpha <= gamma <= beta:
                                    ok_s3 = False
                                    break
                        if not ok_s3:
                            break
                        # Backwards L: r2 < r1, len(r1) > len(r2), beta at (r1,c-1), alpha at (r1,c), gamma at (r2,c-1)
                        for r2 in range(r1):
                            if a[r2] > c - 1 and a[r1] > a[r2]:
                                gamma = cand[(r2, c - 1)]
                                if alpha <= gamma <= beta:
                                    ok_s3 = False
                                    break
                        if not ok_s3:
                            break
                if ok_s3:
                    new_grids.append(cand)
        anchor_grids = new_grids

    # Step 2: for each valid anchor grid, enumerate valid placements of free entries!
    # By S.1, S.2, S.4: for each column c, each free integer v not already an anchor in col c
    # can be placed at most once in col c, and IF placed, its row r is UNIQUELY determined
    # by (S.4): minimal anchor A[r,c] among boxes in col c with v < A[r,c] and (c+1 == a[r] or v >= A[r,c+1]).
    # Wait: could multiple free entries in the SAME box restrict S.2 on the box to the left (r, c-1)?
    # Check: if v is placed in (r, c), S.2 requires A[r, c+1] <= v (for right neighbor) AND all entries in (r, c-1) >= A[r, c],
    # NOT >= v! Because S.2 compares min_entry(left box) >= anchor(right box)!
    # Thus free entries in different columns do NOT interact in S.2, ONLY via uniqueness inside column c and minimal anchor rule (S.4)!
    all_tabs = []
    for g in anchor_grids:
        col_free_choices: list[list[list[tuple[int, int]]]] = []
        for c in range(max_len):
            rows_in_col = [r for r in range(n) if a[r] > c]
            col_anchors = {g[(r, c)] for r in rows_in_col}
            # Find which free entries v in 1..max(col_anchors)-1 have a valid row
            valid_v_placements: list[tuple[int, int]] = []
            max_anc = max(col_anchors)
            for v in range(1, max_anc):
                if v in col_anchors:
                    continue
                eligible = []
                for r in rows_in_col:
                    anc = g[(r, c)]
                    if v < anc and (c + 1 >= a[r] or v >= g[(r, c + 1)]):
                        eligible.append((anc, r))
                if eligible:
                    _, best_r = min(eligible)
                    valid_v_placements.append((best_r, v))
            # Any subset of valid_v_placements can be included in column c!
            k = len(valid_v_placements)
            opts_c: list[list[tuple[int, int]]] = []
            for mask in range(1 << k):
                opts_c.append([valid_v_placements[j] for j in range(k) if (mask >> j) & 1])
            col_free_choices.append(opts_c)

        for free_per_col in product(*col_free_choices):
            rows_built: list[tuple[tuple[int, ...], ...]] = []
            box_sets: dict[tuple[int, int], list[int]] = {
                pos: [val] for pos, val in g.items()
            }
            for c, chosen in enumerate(free_per_col):
                for r, v in chosen:
                    box_sets[(r, c)].append(v)
            for r in range(n):
                row_tup = tuple(tuple(sorted(box_sets[(r, c)])) for c in range(a[r]))
                rows_built.append(row_tup)
            all_tabs.append(tuple(rows_built))
    return all_tabs


def tableau_weight_and_excess(tab, a: tuple[int, ...]) -> tuple[tuple[int, ...], int]:
    n = len(a)
    wt = [0] * n
    tot = 0
    for row in tab:
        for box in row:
            for val in box:
                wt[val - 1] += 1
                tot += 1
    return tuple(wt), tot - sum(a)


def is_meson_highest(tab) -> bool:
    # For every i present in T, either there is an anchor i in row i (0-idx i-1)
    # OR there is an occurrence of next smallest entry i+ (Wait: i^uparrow = next smallest entry >= i+1 appearing in T!)
    # Wait: let's check line 255: "next smallest entry (which we denote i^\uparrow) weakly right of & different box from leftmost i"
    occ: dict[int, list[tuple[int, int, bool]]] = {}
    for r, row in enumerate(tab):
        for c, box in enumerate(row):
            anc = box[-1]
            for val in box:
                occ.setdefault(val, []).append((c, r, val == anc))
    vals_sorted = sorted(occ.keys())
    for idx, i_val in enumerate(vals_sorted):
        entries = occ[i_val]
        cond1 = any(r == i_val - 1 and is_anc for (_, r, is_anc) in entries)
        if cond1:
            continue
        if idx + 1 >= len(vals_sorted):
            return False
        next_val = vals_sorted[idx + 1]
        # leftmost i_val
        c_left, r_left, _ = min(entries, key=lambda x: (x[0], x[1]))
        cond2 = any((c >= c_left) and (c != c_left or r != r_left) for (c, r, _) in occ[next_val])
        if not cond2:
            return False
    return True


def is_quasi_yamanouchi(tab) -> bool:
    # For every i in T: leftmost i is anchor in leftmost column (c=0) of row i (r=i-1),
    # OR there is an (i+1) weakly to the right of leftmost i and in a different box.
    occ: dict[int, list[tuple[int, int, bool]]] = {}
    for r, row in enumerate(tab):
        for c, box in enumerate(row):
            anc = box[-1]
            for val in box:
                occ.setdefault(val, []).append((c, r, val == anc))
    for i_val, entries in occ.items():
        c_left, r_left, anc_left = min(entries, key=lambda x: (x[0], x[1]))
        cond1 = (c_left == 0 and r_left == i_val - 1 and anc_left)
        if cond1:
            continue
        if (i_val + 1) not in occ:
            return False
        cond2 = any((c >= c_left) and (c != c_left or r != r_left) for (c, r, _) in occ[i_val + 1])
        if not cond2:
            return False
    return True


def pierson_involution(tab, a: tuple[int, ...], tab_set: set):
    """Apply Pierson's sign-reversing involution iota on A2P(a) or Q2F(a)."""
    n = len(a)
    max_len = max(a) if a else 0
    present = sorted({v for row in tab for box in row for v in box})
    if not present:
        return tab
    # Try m in ascending order of present entries in tab
    for m in present:
        # Find rightmost column c where a free m can be added OR removed staying in tab_set
        for c in range(max_len - 1, -1, -1):
            rows_in_col = [r for r in range(n) if a[r] > c]
            # Check if free m is already in col c
            free_pos = None
            has_anchor_m = False
            for r in rows_in_col:
                box = tab[r][c]
                if box[-1] == m:
                    has_anchor_m = True
                elif m in box:
                    free_pos = r
            if has_anchor_m:
                continue
            cand_tab = None
            if free_pos is not None:
                # Remove free m from (free_pos, c)
                new_rows = []
                for rr, row in enumerate(tab):
                    if rr != free_pos:
                        new_rows.append(row)
                    else:
                        new_row = list(row)
                        new_row[c] = tuple(x for x in row[c] if x != m)
                        new_rows.append(tuple(new_row))
                cand_tab = tuple(new_rows)
            else:
                # Try adding free m according to (S.4)
                eligible = []
                for r in rows_in_col:
                    anc = tab[r][c][-1]
                    if m < anc and (c + 1 >= a[r] or m >= tab[r][c + 1][-1]):
                        eligible.append((anc, r))
                if eligible:
                    _, best_r = min(eligible)
                    new_rows = []
                    for rr, row in enumerate(tab):
                        if rr != best_r:
                            new_rows.append(row)
                        else:
                            new_row = list(row)
                            new_row[c] = tuple(sorted(row[c] + (m,)))
                            new_rows.append(tuple(new_row))
                    cand_tab = tuple(new_rows)
            if cand_tab is not None and cand_tab in tab_set:
                return cand_tab
    return tab


def is_nz_weakly_decreasing(a: tuple[int, ...]) -> bool:
    nz = nz_parts(a)
    return all(nz[i] >= nz[i + 1] for i in range(len(nz) - 1))


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. Paper Example (a=(0,0,1,2)): Q sum & M sum polynomials & -1 evaluation
    a_ex1 = (0, 0, 1, 2)
    t_ssf = enum_tableaux(a_ex1, quasi=False)
    t_qssf = enum_tableaux(a_ex1, quasi=True)
    a2p_ex1 = [t for t in t_ssf if is_meson_highest(t)]
    q2f_ex1 = [t for t in t_qssf if is_quasi_yamanouchi(t)]
    q_deg: dict[int, int] = {}
    for t in a2p_ex1:
        _, ex = tableau_weight_and_excess(t, a_ex1)
        q_deg[ex] = q_deg.get(ex, 0) + 1
    m_deg: dict[int, int] = {}
    for t in q2f_ex1:
        _, ex = tableau_weight_and_excess(t, a_ex1)
        m_deg[ex] = m_deg.get(ex, 0) + 1
    assert q_deg == {0: 1, 1: 1, 2: 2, 3: 2, 4: 1, 5: 1}, f"Bad Q deg: {q_deg}"
    assert m_deg == {0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1}, f"Bad M deg: {m_deg}"
    checks += 2
    sig_parts.append(f"ex1_Q={sorted(q_deg.items())}_M={sorted(m_deg.items())}")

    # 2. Example 2.13 (a=(0,0,2,2)): nonzero parts (2,2) weakly decreasing -> sum = 1
    a_ex2 = (0, 0, 2, 2)
    a2p_ex2 = [t for t in enum_tableaux(a_ex2, quasi=False) if is_meson_highest(t)]
    q2_deg: dict[int, int] = {}
    for t in a2p_ex2:
        _, ex = tableau_weight_and_excess(t, a_ex2)
        q2_deg[ex] = q2_deg.get(ex, 0) + 1
    assert q2_deg == {0: 3, 1: 4, 2: 3, 3: 2, 4: 1}, f"Bad ex2 deg: {q2_deg}"
    assert sum(((-1) ** e) * c for e, c in q2_deg.items()) == 1
    checks += 2
    sig_parts.append(f"ex2_Q={sorted(q2_deg.items())}")

    # 3. Exhaustive check over weak compositions a of n=3 (|a| <= 4) and paper tests
    # Checks: Theorem 3.12 (A_a = sum Q \bar P), Theorem 4.12 (Q_a = sum M \bar F),
    # involution iota^2 = id, parity flip, unique fixed point iff nz weakly decreasing,
    # and Theorem 1.1 sum(-1) == expected!
    test_comps = [(0, 0, 1, 2), (0, 0, 2, 2), (0, 2, 0, 1)]
    for x0 in range(5):
        for x1 in range(5 - x0):
            for x2 in range(5 - x0 - x1):
                if x0 + x1 + x2 >= 1:
                    test_comps.append((x0, x1, x2))

    verified_comps = 0
    for a in test_comps:
        ssf = enum_tableaux(a, quasi=False)
        qssf = enum_tableaux(a, quasi=True)
        a2p = [t for t in ssf if is_meson_highest(t)]
        q2f = [t for t in qssf if is_quasi_yamanouchi(t)]
        a2p_set = set(a2p)
        q2f_set = set(q2f)
        assert len(a2p_set) == len(a2p) and len(q2f_set) == len(q2f)

        # Direct polynomial identity verification for n=3 and small n=4
        if sum(a) <= 4:
            lhs_A: dict = {}
            for t in ssf:
                wt, ex = tableau_weight_and_excess(t, a)
                lhs_A[(ex, wt)] = lhs_A.get((ex, wt), 0) + 1
            rhs_A: dict = {}
            for t in a2p:
                wt, ex = tableau_weight_and_excess(t, a)
                rhs_A = poly_add(rhs_A, poly_scale_beta(kaon_poly(wt), ex))
            assert lhs_A == rhs_A, f"Thm 3.12 failed on {a}"

            lhs_Q: dict = {}
            for t in qssf:
                wt, ex = tableau_weight_and_excess(t, a)
                lhs_Q[(ex, wt)] = lhs_Q.get((ex, wt), 0) + 1
            rhs_Q: dict = {}
            for t in q2f:
                wt, ex = tableau_weight_and_excess(t, a)
                rhs_Q = poly_add(rhs_Q, poly_scale_beta(glide_poly(wt), ex))
            assert lhs_Q == rhs_Q, f"Thm 4.12 failed on {a}"
            checks += 2

        expected_sum = 1 if is_nz_weakly_decreasing(a) else 0
        for name, tab_list, tab_set in (("A2P", a2p, a2p_set), ("Q2F", q2f, q2f_set)):
            fixed = []
            alt_sum = 0
            for t in tab_list:
                _, ex_t = tableau_weight_and_excess(t, a)
                alt_sum += 1 if (ex_t % 2 == 0) else -1
                it = pierson_involution(t, a, tab_set)
                assert it in tab_set
                iit = pierson_involution(it, a, tab_set)
                assert iit == t, f"iota not involution on {a} {name}"
                if it == t:
                    fixed.append((t, ex_t))
                else:
                    _, ex_it = tableau_weight_and_excess(it, a)
                    assert abs(ex_it - ex_t) == 1, f"Not +-1 flip on {a} {name}"
            assert len(fixed) == expected_sum, f"Fixed point count mismatch on {a} {name}: {len(fixed)} vs {expected_sum}"
            if expected_sum == 1:
                assert fixed[0][1] == 0
            assert alt_sum == expected_sum
            checks += 1
        verified_comps += 1

    sig_parts.append(f"verified_comps={verified_comps}")
    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"VERIFIED_COMPOSITIONS={verified_comps}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
