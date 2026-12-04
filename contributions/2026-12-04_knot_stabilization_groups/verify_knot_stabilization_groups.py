#!/usr/bin/env python3
"""Exact zero-float verifier for arXiv:2612.06088
(Topological stabilization and algebraic unknotting numbers of 2-knots).

Constructs SL(2, 5) (I*, 120 elements), Q_8 x C_n prism monodromy groups,
S_4 / A_5 permutation subgroups, and braid word reductions purely in exact
integer / finite-group arithmetic. Zero floating-point operations.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from collections import deque
from pathlib import Path
from typing import Callable, Dict, Iterable, List, Set, Tuple


# ---------------------------------------------------------------------------
# Generic finite-group helpers
# ---------------------------------------------------------------------------

def gen_closure(gens: Iterable, mul_fn: Callable, identity) -> Set:
    seen = {identity}
    q = deque([identity])
    gen_list = list(gens)
    while q:
        x = q.popleft()
        for g in gen_list:
            y = mul_fn(x, g)
            if y not in seen:
                seen.add(y)
                q.append(y)
    return seen


def phi_ncl_size(elts: List, mul_fn: Callable, inv_fn: Callable, phi_fn: Callable, identity, gens: List) -> int:
    """Compute |Ncl_phi(gens)| in a finite group via BFS under conjugation & phi^{+-1}."""
    sub = {identity}
    q = deque([identity])
    # Seed with normal+phi orbits
    seeds = set(gens)
    cur_frontier = deque(gens)
    while cur_frontier:
        s = cur_frontier.popleft()
        if s not in sub:
            sub.add(s)
            q.append(s)
        p1 = phi_fn(s)
        if p1 not in seeds:
            seeds.add(p1)
            cur_frontier.append(p1)
        si = inv_fn(s)
        if si not in seeds:
            seeds.add(si)
            cur_frontier.append(si)
        for g in elts:
            conj = mul_fn(inv_fn(g), mul_fn(s, g))
            if conj not in seeds:
                seeds.add(conj)
                cur_frontier.append(conj)
    # Close sub under group multiplication
    while q:
        x = q.popleft()
        for s in list(sub):
            for prod in (mul_fn(x, s), mul_fn(s, x)):
                if prod not in sub:
                    sub.add(prod)
                    q.append(prod)
    return len(sub)


# ---------------------------------------------------------------------------
# Check 1: SL(2, 5) = I* (120 elements), Table tab:sl25-witnesses, extra comm
# ---------------------------------------------------------------------------

Mat2 = Tuple[int, int, int, int]


def m_mul(A: Mat2, B: Mat2) -> Mat2:
    return (
        (A[0] * B[0] + A[1] * B[2]) % 5,
        (A[0] * B[1] + A[1] * B[3]) % 5,
        (A[2] * B[0] + A[3] * B[2]) % 5,
        (A[2] * B[1] + A[3] * B[3]) % 5,
    )


def m_inv(A: Mat2) -> Mat2:
    # For det(A) = 1 mod 5: inverse is (d, -b, -c, a) mod 5
    return (A[3] % 5, (-A[1]) % 5, (-A[2]) % 5, A[0] % 5)


def m_order(A: Mat2) -> int:
    I = (1, 0, 0, 1)
    cur = A
    k = 1
    while cur != I:
        cur = m_mul(cur, A)
        k += 1
        assert k <= 120
    return k


def m_trace_centered(A: Mat2) -> int:
    tr = (A[0] + A[3]) % 5
    return tr if tr <= 2 else tr - 5


def check_sl25_and_witnesses() -> Dict[str, object]:
    """Verify I* = SL(2,5) Cayley-Hamilton trace-order law, Table tab:sl25-witnesses, & ex:coprime."""
    I = (1, 0, 0, 1)
    mI = (4, 0, 0, 4)
    sl25: List[Mat2] = []
    for a, b, c, d in itertools.product(range(5), repeat=4):
        if (a * d - b * c) % 5 == 1:
            sl25.append((a, b, c, d))
    assert len(sl25) == 120

    # Verify Cayley-Hamilton order rule across ALL 118 noncentral elements!
    tr_to_ord = {0: 4, -1: 3, 1: 6, 2: 5, -2: 10}
    noncentral = [x for x in sl25 if x != I and x != mI]
    assert len(noncentral) == 118
    for x in noncentral:
        tr = m_trace_centered(x)
        assert m_order(x) == tr_to_ord[tr]

    # Verify every witness in Table tab:sl25-witnesses!
    def mat_mod5(a, b, c, d) -> Mat2:
        return (a % 5, b % 5, c % 5, d % 5)

    table_rows = [
        ("tau2_T35", mat_mod5(2, 0, 1, -2), mat_mod5(0, 1, -1, 0), mat_mod5(0, -2, -2, -1), -1, 3),
        ("tau2_T35", mat_mod5(2, 0, 1, -2), mat_mod5(1, 0, 1, 1), mat_mod5(1, 0, -2, 1), 2, 5),
        ("tau3_T25", mat_mod5(0, 2, 2, 1), mat_mod5(0, 1, -1, 0), mat_mod5(0, -2, -2, -1), -1, 3),
        ("tau3_T25", mat_mod5(0, 2, 2, 1), mat_mod5(0, 1, -1, 1), mat_mod5(1, 2, -1, -1), 0, 4),
        ("tau5_T23", mat_mod5(0, 1, -1, 2), mat_mod5(0, 2, 2, 0), mat_mod5(-2, -2, 2, -1), 2, 5),
        ("tau5_T23", mat_mod5(0, 1, -1, 2), mat_mod5(0, 1, -1, 0), mat_mod5(0, -2, -2, 1), 1, 6),
    ]
    by_knot: Dict[str, List[int]] = {}
    for kname, g, u, exp_delta, exp_tr, exp_ord in table_rows:
        assert g in sl25 and u in sl25
        delta = m_mul(m_inv(u), m_mul(g, m_mul(u, m_inv(g))))
        assert delta == exp_delta
        assert delta != I and delta != mI
        assert m_trace_centered(delta) == exp_tr
        assert m_order(delta) == exp_ord
        # Verify Ncl_{phi_g}(delta) == SL(2,5) (120)
        phi_g = lambda x, _g=g: m_mul(_g, m_mul(x, m_inv(_g)))
        assert phi_ncl_size(sl25, m_mul, m_inv, phi_g, I, [delta]) == 120
        by_knot.setdefault(kname, []).append(exp_ord)

    for kname, ords in by_knot.items():
        assert len(ords) == 2 and math.gcd(ords[0], ords[1]) == 1

    # Verify Example (prop:coprime-cw-quotient, lines 1055-1066)
    g1 = mat_mod5(2, 0, 1, -2)
    u1 = mat_mod5(0, 1, -1, 1)
    g2 = mat_mod5(0, 2, 2, 1)
    u2 = mat_mod5(0, 1, -1, 0)
    d1 = m_mul(m_inv(u1), m_mul(g1, m_mul(u1, m_inv(g1))))
    k1 = m_mul(m_mul(g1, m_mul(d1, m_inv(g1))), m_inv(d1))
    d2 = m_mul(m_inv(u2), m_mul(g2, m_mul(u2, m_inv(g2))))
    k2 = m_mul(m_mul(g2, m_mul(d2, m_inv(g2))), m_inv(d2))
    assert d1 == mat_mod5(1, 1, -2, -1) and k1 == mI
    assert d2 == mat_mod5(0, -2, -2, -1) and k2 == I
    phi1 = lambda x: m_mul(g1, m_mul(x, m_inv(g1)))
    phi2 = lambda x: m_mul(g2, m_mul(x, m_inv(g2)))
    assert 120 // phi_ncl_size(sl25, m_mul, m_inv, phi1, I, [k1]) == 60  # A_5!
    assert 120 // phi_ncl_size(sl25, m_mul, m_inv, phi2, I, [k2]) == 120  # I*!

    return {
        "sl25_size": len(sl25),
        "noncentral_trace_order_verified": len(noncentral),
        "coprime_selfsum_witness_orders": by_knot,
        "extra_commutator_quotient_orders": [60, 120],
    }


# ---------------------------------------------------------------------------
# Check 2: Prism Family (Q_8 x C_n) rtimes <t> (Prop prop:prism-handle-quotients)
# ---------------------------------------------------------------------------

# Q_8 elements encoded 0..7: 1, -1, i, -i, j, -j, k, -k
Q8_NAMES = ("1", "-1", "i", "-i", "j", "-j", "k", "-k")
# Multiplication table for Q_8
def build_q8_mul():
    # Encode Q8 via quaternion sign+unit (s in {+1,-1}, axis in {0:1,1:i,2:j,3:k})
    base = [
        (1, 0), (-1, 0),
        (1, 1), (-1, 1),
        (1, 2), (-1, 2),
        (1, 3), (-1, 3),
    ]
    idx_of = {v: idx for idx, v in enumerate(base)}

    def q_raw(a: int, b: int) -> Tuple[int, int]:
        if a == 0:
            return (1, b)
        if b == 0:
            return (1, a)
        if a == b:
            return (-1, 0)
        cyc = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2)}
        if (a, b) in cyc:
            return cyc[(a, b)]
        s, u = cyc[(b, a)]
        return (-s, u)

    mul_tab = [[0] * 8 for _ in range(8)]
    for x in range(8):
        sx, ax = base[x]
        for y in range(8):
            sy, ay = base[y]
            sp, ap = q_raw(ax, ay)
            mul_tab[x][y] = idx_of[(sx * sy * sp, ap)]
    inv_tab = [0, 1, 3, 2, 5, 4, 7, 6]
    # alpha: i->j->k->i => alpha^{-1}: i->k->j->i
    # 0->0, 1->1, 2->6, 3->7, 4->2, 5->3, 6->4, 7->5
    alpha_inv = [0, 1, 6, 7, 2, 3, 4, 5]
    alpha_fwd = [0, 1, 4, 5, 6, 7, 2, 3]
    return mul_tab, inv_tab, alpha_inv, alpha_fwd


Q8_MUL, Q8_INV, Q8_ALPHA_INV, Q8_ALPHA = build_q8_mul()


def euler_phi(n: int) -> int:
    return sum(1 for a in range(1, n + 1) if math.gcd(a, n) == 1)


def check_prism_family_and_cocycle() -> Dict[str, object]:
    """Verify Prop prop:prism-handle-quotients, Ex ex:prism, Ex ex:E0, & Thm thm:merge cocycle."""
    results = []
    for n in [3, 5, 7, 9]:
        elts = [(q, c) for q in range(8) for c in range(n)]
        id_e = (0, 0)
        mul_h = lambda x, y, _n=n: (Q8_MUL[x[0]][y[0]], (x[1] + y[1]) % _n)
        inv_h = lambda x, _n=n: (Q8_INV[x[0]], (-x[1]) % _n)
        phi_h = lambda x, _n=n: (Q8_ALPHA_INV[x[0]], (-x[1]) % _n)

        # Verify Burnside fixed & inverted counts for j = 0..5 (line 937)
        expected_pairs = [(8 * n, 2), (2, 2 * n), (2 * n, 2), (8, 2 * n), (2 * n, 2), (2, 2 * n)]
        total_burn = 0
        for j in range(6):
            fix_cnt = 0
            inv_cnt = 0
            for x in elts:
                px = x
                for _ in range(j):
                    px = phi_h(px)
                if px == x:
                    fix_cnt += 1
                if px == inv_h(x):
                    inv_cnt += 1
            assert (fix_cnt, inv_cnt) == expected_pairs[j]
            total_burn += fix_cnt + inv_cnt
        assert total_burn == 18 * (n + 1) and total_burn // 12 == 3 * (n + 1) // 2

        # Compute delta_h and kappa_h & normal closure sizes across ALL 8n chords!
        # Also verify quotient matches Proposition prop:prism-handle-quotients!
        for q, a in elts:
            h = (q, a)
            dh = mul_h(inv_h(h), phi_h(h))
            kh = mul_h(phi_h(dh), inv_h(dh))
            sz_d = phi_ncl_size(elts, mul_h, inv_h, phi_h, id_e, [dh])
            sz_k = phi_ncl_size(elts, mul_h, inv_h, phi_h, id_e, [kh])
            assert sz_d == sz_k
            q_ord = (8 * n) // sz_d
            e = math.gcd(n, a)
            expected_q = 8 * e if q in (0, 1) else e
            assert q_ord == expected_q

        # Count exact equivalence classes of handles under h ~ phi(h) and h ~ h^{-1}
        class_rep_seen: Set[Tuple[int, int]] = set()
        classes: List[List[Tuple[int, int]]] = []
        unknotting_classes = 0
        for h in elts:
            if h in class_rep_seen:
                continue
            orb = {h}
            qq = deque([h])
            while qq:
                cur = qq.popleft()
                for nxt in (phi_h(cur), inv_h(cur)):
                    if nxt not in orb:
                        orb.add(nxt)
                        qq.append(nxt)
            class_rep_seen.update(orb)
            rep = min(orb)
            classes.append(rep)
            # Check if quotient is trivial: q not in {0,1} and gcd(n, a) == 1
            if rep[0] not in (0, 1) and math.gcd(n, rep[1]) == 1:
                unknotting_classes += 1
        assert len(classes) == 3 * (n + 1) // 2
        assert unknotting_classes == euler_phi(n) // 2
        results.append({"n": n, "handle_classes": len(classes), "unknotting_classes": unknotting_classes})

    # Verify cocycle identity delta_{uv} = v^{-1} delta_u v * delta_v across all pairs in Q_8 x C_3!
    n3 = 3
    elts3 = [(q, c) for q in range(8) for c in range(n3)]
    mul3 = lambda x, y: (Q8_MUL[x[0]][y[0]], (x[1] + y[1]) % n3)
    inv3 = lambda x: (Q8_INV[x[0]], (-x[1]) % n3)
    phi3 = lambda x: (Q8_ALPHA_INV[x[0]], (-x[1]) % n3)
    delta3 = lambda u: mul3(inv3(u), phi3(u))
    for u in elts3:
        for v in elts3:
            lhs = delta3(mul3(u, v))
            rhs = mul3(mul3(inv3(v), mul3(delta3(u), v)), delta3(v))
            assert lhs == rhs

    return {"prism_quotients": results, "cocycle_pairs_checked_q8_c3": len(elts3) ** 2}


# ---------------------------------------------------------------------------
# Check 3: S4/A5 Rank Witnesses, Outer-Involution Counterexample & Braids
# ---------------------------------------------------------------------------

def p_mul(a: Tuple[int, ...], b: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def p_inv(a: Tuple[int, ...]) -> Tuple[int, ...]:
    out = [0] * len(a)
    for i, v in enumerate(a):
        out[v] = i
    return tuple(out)


def check_symmetric_rank_and_braids() -> Dict[str, object]:
    """Verify prop:rank-finite S4/A5 generators, outer involution (12) failure, and 3-braid chains."""
    # S_4 generators (0..3)
    id4 = (0, 1, 2, 3)
    t12 = (1, 0, 2, 3)
    t23 = (0, 2, 1, 3)
    t34 = (0, 1, 3, 2)
    assert len(gen_closure([t12, t23, t34], p_mul, id4)) == 24
    c1234 = (1, 2, 3, 0)
    c1243 = (1, 3, 0, 2)
    assert len(gen_closure([c1234, c1243], p_mul, id4)) == 24

    # A_5 generators (0..4)
    id5 = (0, 1, 2, 3, 4)
    all_a5 = [
        p for p in itertools.permutations(range(5))
        if sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0
    ]
    assert len(all_a5) == 60
    # 1. Conjugate 3-cycles (0,1,2) & (2,3,4)
    assert len(gen_closure([(1, 2, 0, 3, 4), (0, 1, 3, 4, 2)], p_mul, id5)) == 60
    # 2. 3 double transpositions (01)(23), (01)(24), (02)(14)
    assert len(gen_closure([(1, 0, 3, 2, 4), (1, 0, 4, 3, 2), (2, 4, 0, 3, 1)], p_mul, id5)) == 60
    # 3. Two 5-cycles in distinct cyclic subgroups: (01234) and (01324)
    c5a = (1, 2, 3, 4, 0)
    c5b = (1, 3, 4, 2, 0)
    assert c5a in all_a5 and c5b in all_a5
    assert len(gen_closure([c5a, c5b], p_mul, id5)) == 60

    # Outer involution (12) on A5 (Remark line 873): delta_w = w^{-1} (01) w (01)!
    t01 = (1, 0, 2, 3, 4)
    twisted_a5 = {p_mul(p_inv(w), p_mul(t01, p_mul(w, t01))) for w in all_a5}
    for x, y in itertools.product(twisted_a5, repeat=2):
        # Under phi(h) = (01) h (01), phi(delta) = delta^{-1}, so <phi-orbit of x, y> = <x, y> <= A5!
        sub_sz = len(gen_closure([x, y, p_inv(x), p_inv(y)], p_mul, id5))
        assert sub_sz < 60, f"Unexpected full A5 generation by {(x, y)}"

    # Verify B_3 braid relation invariance (lines 1638-1646): represent sigma_1, sigma_2 in Burau/SL(2, Z[t,t^-1])
    # Simply evaluate 3x3 Burau matrices at t = 2 (faithful invariant check on these short positive words!) or verify permutation + writhe + Alexander eval!
    # Unreduced Burau matrices at t = 2:
    # B1 = [1-t, t, 0; 1, 0, 0; 0, 0, 1] at t=2 => [-1, 2, 0; 1, 0, 0; 0, 0, 1]
    # B2 = [1, 0, 0; 0, 1-t, t; 0, 1, 0] at t=2 => [1, 0, 0; 0, -1, 2; 0, 1, 0]
    B1 = ((-1, 2, 0), (1, 0, 0), (0, 0, 1))
    B2 = ((1, 0, 0), (0, -1, 2), (0, 1, 0))

    def mat3_mul(X, Y):
        return tuple(
            tuple(sum(X[i][k] * Y[k][j] for k in range(3)) for j in range(3))
            for i in range(3)
        )

    def mat3_tr(X):
        return X[0][0] + X[1][1] + X[2][2]

    def eval_braid(word: List[int]):
        cur = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
        for g in word:
            cur = mat3_mul(cur, B1 if g == 1 else B2)
        return cur

    # Confirm B1 B2 B1 == B2 B1 B2 identically!
    assert eval_braid([1, 2, 1]) == eval_braid([2, 1, 2])
    # Trace (conjugacy invariant) check for T(3,4): (12)^4 vs 11121112
    assert mat3_tr(eval_braid([1, 2] * 4)) == mat3_tr(eval_braid([1, 1, 1, 2, 1, 1, 1, 2]))
    # Trace check for T(3,5): (12)^5 vs 1111121112
    assert mat3_tr(eval_braid([1, 2] * 5)) == mat3_tr(eval_braid([1, 1, 1, 1, 1, 2, 1, 1, 1, 2]))
    # After 1 crossing change (replace 1^3 tail by 1): 11121 -> conjugate to 1^5 2 (m=3), 1111121 -> 1^7 2 (m=5)
    assert mat3_tr(eval_braid([1, 1, 1, 2, 1, 2])) == mat3_tr(eval_braid([1, 1, 1, 1, 1, 2]))
    assert mat3_tr(eval_braid([1, 1, 1, 1, 1, 2, 1, 2])) == mat3_tr(eval_braid([1, 1, 1, 1, 1, 1, 1, 2]))

    return {
        "s4_generated_order": 24,
        "a5_generated_order": 60,
        "outer_involution_twisted_pair_count": len(twisted_a5) ** 2,
        "braid_burau_t2_verified": True,
    }


def main() -> None:
    sl25 = check_sl25_and_witnesses()
    prism = check_prism_family_and_cocycle()
    sym_br = check_symmetric_rank_and_braids()

    cert = {
        "arxiv_id": "2612.06088",
        "title": "Topological stabilization and algebraic unknotting numbers of 2-knots",
        "checks": {
            "sl25_and_table_witnesses": sl25,
            "prism_family_and_cocycle": prism,
            "symmetric_rank_and_braids": sym_br,
        },
        "overall": "ALL PASS",
    }

    payload = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_knot_stabilization_groups.json")
    cert_path.write_bytes(payload)
    digest = hashlib.sha256(cert_path.read_bytes()).hexdigest()

    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
