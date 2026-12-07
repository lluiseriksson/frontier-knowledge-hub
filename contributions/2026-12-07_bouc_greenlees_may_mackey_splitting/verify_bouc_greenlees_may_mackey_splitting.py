#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact-Q verifier for arXiv:2405.18885
(Serge Bouc, Ivo Dell'Ambrogio, Ruben Martos: A general Greenlees-May splitting principle).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import product

PASSED = 0
DIGEST_ITEMS: list[tuple[str, object]] = []


def chk(name: str, cond: bool, val: object = True) -> None:
    global PASSED
    if not cond:
        raise AssertionError(f"CHECK FAILED: {name} -> {val!r}")
    PASSED += 1
    DIGEST_ITEMS.append((name, val))


def qmat_inv(mat: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(mat)
    aug = [row[:] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(mat)]
    for col in range(n):
        piv = next(r for r in range(col, n) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        aug[col] = [x / div for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                aug[r] = [aug[r][c] - fac * aug[col][c] for c in range(2 * n)]
    return [row[n:] for row in aug]


# Finite groups represented as permutation tables on {0..n-1}
def make_group(n: int, gens: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    id_p = tuple(range(n))
    seen = {id_p}
    q = [id_p]
    while q:
        cur = q.pop(0)
        for g in gens + [tuple(p.index(i) for i in range(n)) for p in gens]:
            nxt = tuple(cur[g[i]] for i in range(n))
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return sorted(seen)


def compose(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def inv(a: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a.index(i) for i in range(len(a)))


def subgroups(G: list[tuple[int, ...]]) -> list[frozenset[tuple[int, ...]]]:
    id_p = G[0]
    subs = {frozenset([id_p])}
    changed = True
    while changed:
        changed = False
        for H in list(subs):
            for g in G:
                if g not in H:
                    # closure of H union {g}
                    cur = set(H) | {g}
                    grow = True
                    while grow:
                        grow = False
                        for a in list(cur):
                            for b in list(cur):
                                ab = compose(a, b)
                                if ab not in cur:
                                    cur.add(ab)
                                    grow = True
                    fs = frozenset(cur)
                    if fs not in subs:
                        subs.add(fs)
                        changed = True
    return sorted(subs, key=lambda h: (len(h), sorted(h)))


def conjugacy_classes_of_subgroups(G: list[tuple[int, ...]]) -> list[list[frozenset[tuple[int, ...]]]]:
    subs = subgroups(G)
    classes: list[list[frozenset[tuple[int, ...]]]] = []
    seen: set[frozenset[tuple[int, ...]]] = set()
    for H in subs:
        if H in seen:
            continue
        cls_set = set()
        for g in G:
            gi = inv(g)
            cH = frozenset(compose(g, compose(h, gi)) for h in H)
            cls_set.add(cH)
        cls = sorted(cls_set, key=lambda s: sorted(s))
        for s in cls:
            seen.add(s)
        classes.append(cls)
    return classes


def burnside_analysis(name: str, G: list[tuple[int, ...]]) -> None:
    order_G = len(G)
    classes = conjugacy_classes_of_subgroups(G)
    reps = [cls[0] for cls in classes]
    k = len(reps)

    # Mark matrix M[i][j] = |[G/H_i]^{H_j}| = #{gH_i : H_j * gH_i = gH_i}
    # A coset g H_i is fixed by H_j iff g^{-1} H_j g <= H_i.
    M: list[list[Fraction]] = [[Fraction(0) for _ in range(k)] for _ in range(k)]
    # Precompute cosets of H_i
    cosets_list = []
    for Hi in reps:
        cosets = []
        used = set()
        for g in G:
            if g in used:
                continue
            c = frozenset(compose(g, h) for h in Hi)
            used |= c
            cosets.append((g, c))
        cosets_list.append(cosets)

    for i, Hi in enumerate(reps):
        for j, Hj in enumerate(reps):
            fixed = 0
            for g, _ in cosets_list[i]:
                gi = inv(g)
                if all(compose(gi, compose(h, g)) in Hi for h in Hj):
                    fixed += 1
            M[i][j] = Fraction(fixed)
            # Mark on diag is |W_G(H_i)| = |N_G(H_i)| / |H_i|
            if i == j:
                norm_i = sum(1 for g in G if all(compose(g, compose(h, inv(g))) in Hi for h in Hi))
                chk(f"{name}_mark_diag_weyl_{i}", fixed * len(Hi) == norm_i, fixed)

    # Burnside multiplication tensor: [G/H_a] * [G/H_b] = sum_c coeff_c [G/H_c]
    # Because ghost map phi: Q B(G) -> Q^k sending basis x to vector of marks is a ring isomorphism!
    Minv = qmat_inv(M)

    def mul_vec(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
        gu = [sum(u[i] * M[i][j] for i in range(k)) for j in range(k)]
        gv = [sum(v[i] * M[i][j] for i in range(k)) for j in range(k)]
        gp = [gu[j] * gv[j] for j in range(k)]
        return [sum(gp[j] * Minv[j][c] for j in range(k)) for c in range(k)]

    # Verify integral structure constants of B(G)
    for a in range(k):
        ea = [Fraction(1 if i == a else 0) for i in range(k)]
        for b in range(a, k):
            eb = [Fraction(1 if i == b else 0) for i in range(k)]
            prod_ab = mul_vec(ea, eb)
            chk(f"{name}_burnside_integral_{a}_{b}", all(c.denominator == 1 and c >= 0 for c in prod_ab), [str(x) for x in prod_ab])

    # Primitive orthogonal idempotents e_j: phi(e_j) has 1 at index j and 0 elsewhere => e_j = row j of Minv!
    idemps = [Minv[j][:] for j in range(k)]
    for j in range(k):
        ej = idemps[j]
        # Verify |G| * e_j has integral coefficients (so splitting holds over Z[|G|^{-1}]!)
        scaled = [Fraction(order_G) * c for c in ej]
        chk(f"{name}_idemp_{j}_denom_divides_G", all(c.denominator == 1 for c in scaled), [str(x) for x in ej])
        # Verify e_j^2 = e_j
        chk(f"{name}_idemp_{j}_square", mul_vec(ej, ej) == ej, True)
        # Verify Brauer ghost at H_j is 1 and at other H_m is 0
        ghost_j = [sum(ej[i] * M[i][m] for i in range(k)) for m in range(k)]
        expected = [Fraction(1 if m == j else 0) for m in range(k)]
        chk(f"{name}_idemp_{j}_ghost", ghost_j == expected, [str(x) for x in ghost_j])
        # Verify transfer from strictly smaller subgroup K < H_j maps to 0 under j-th ghost component
        for s in range(j):
            es = [Fraction(1 if i == s else 0) for i in range(k)]
            if len(reps[s]) < len(reps[j]):
                # transfer [G/H_s] already has 0 marks on H_j if H_j doesn't conjugate into H_s
                chk(f"{name}_transfer_{s}_vanishes_on_{j}", M[s][j] == 0, str(M[s][j]))

    # Orthogonality and partition of unity
    for a in range(k):
        for b in range(a + 1, k):
            chk(f"{name}_idemp_orthog_{a}_{b}", mul_vec(idemps[a], idemps[b]) == [Fraction(0)] * k, True)

    sum_idemps = [sum(idemps[j][i] for j in range(k)) for i in range(k)]
    # Unit in B(G) is [G/G] which is reps[k-1]
    unit = [Fraction(1 if i == k - 1 else 0) for i in range(k)]
    chk(f"{name}_idemp_sum_one", sum_idemps == unit, [str(x) for x in sum_idemps])


def verify_mackey_double_coset_s3() -> None:
    # G = S_3, H = <(0 1)> (order 2), K = <(1 2)> (order 2)
    G = make_group(3, [(1, 0, 2), (1, 2, 0)])
    H = frozenset([(0, 1, 2), (1, 0, 2)])
    K = frozenset([(0, 1, 2), (0, 2, 1)])
    # Number of K\G/H double cosets in S_3: |G|=6; |K \cap H|=1 gives size |K||H|/1 = 4, and K g H with g=(0 2) gives K g H of size 2
    dcosets = []
    used = set()
    for g in G:
        if g in used:
            continue
        dc = frozenset(compose(k, compose(g, h)) for k in K for h in H)
        used |= dc
        dcosets.append((g, dc))
    chk("s3_double_cosets_count", len(dcosets) == 2, len(dcosets))
    sizes = sorted(len(dc) for _, dc in dcosets)
    chk("s3_double_cosets_sizes", sizes == [2, 4], sizes)
    # Sum of indices |K : K \cap gHg^{-1}| in Mackey formula matches |G/H| = 3
    idx_sum = 0
    for g, _ in dcosets:
        gi = inv(g)
        gHgi = frozenset(compose(g, compose(h, gi)) for h in H)
        inter = K & gHgi
        idx_sum += len(K) // len(inter)
    chk("s3_mackey_index_sum", idx_sum == len(G) // len(H), idx_sum)


def verify_skew_group_ring_brauer_module() -> None:
    # Skew group ring Rbar(H) x_c W_G(H) where Rbar = Z[1/2][w]/(w^2 + w + 1) (zeta_3), W = C_2 = {1, s} acting by s(w) = w^2 = -1 - w
    def mul_r(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        # (a0 + a1 w)(b0 + b1 w) = (a0 b0 - a1 b1) + (a0 b1 + a1 b0 - a1 b1) w
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])

    def act_s(a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        # a0 + a1 (-1 - w) = (a0 - a1) - a1 w
        return (a[0] - a[1], -a[1])

    def add_r(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (a[0] + b[0], a[1] + b[1])

    # Skew element (r_0, r_s) = r_0 * 1 + r_s * s with s * r = act_s(r) * s
    def mul_skew(x, y):
        x0, x1 = x
        y0, y1 = y
        c0 = add_r(mul_r(x0, y0), mul_r(x1, act_s(y1)))
        c1 = add_r(mul_r(x0, y1), mul_r(x1, act_s(y0)))
        return (c0, c1)

    elems = [((Fraction(a), Fraction(b)), (Fraction(c), Fraction(d)))
             for a, b, c, d in product([-1, 0, 1], repeat=4)]
    sample = elems[::7][:8]
    for x in sample:
        for y in sample:
            for z in sample[:4]:
                chk("skew_ring_assoc", mul_skew(mul_skew(x, y), z) == mul_skew(x, mul_skew(y, z)), True)


def main() -> None:
    burnside_analysis("C2", make_group(2, [(1, 0)]))
    burnside_analysis("C3", make_group(3, [(1, 2, 0)]))
    burnside_analysis("C4", make_group(4, [(1, 2, 3, 0)]))
    burnside_analysis("V4", make_group(4, [(1, 0, 3, 2), (2, 3, 0, 1)]))
    burnside_analysis("S3", make_group(3, [(1, 0, 2), (1, 2, 0)]))
    burnside_analysis("D4", make_group(4, [(1, 2, 3, 0), (0, 3, 2, 1)]))
    verify_mackey_double_coset_s3()
    verify_skew_group_ring_brauer_module()

    payload = json.dumps(
        [(k, repr(v)) for k, v in DIGEST_ITEMS],
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    cert_sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS_PASSED={PASSED}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
