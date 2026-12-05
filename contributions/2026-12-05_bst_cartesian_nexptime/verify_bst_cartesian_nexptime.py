"""Zero-float exact HF-set, carry-pivot grid & ordered-certificate verifier for arXiv:2611.38720
(Cantone-Ursino: Cartesian Products in Boolean Set Theory: NEXPTIME-Completeness of Satisfiability).
"""

from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path


def hf_ordinal(k: int) -> frozenset:
    """Construct finite von Neumann ordinal k."""
    cur: frozenset = frozenset()
    for _ in range(k):
        cur = cur | frozenset({cur})
    return cur


def hf_rank(x: frozenset) -> int:
    """Compute exact well-founded set rank."""
    if not x:
        return 0
    return 1 + max(hf_rank(el) for el in x)


def upair(a, b) -> frozenset:
    return frozenset({a, b})


def kpair(a, b) -> frozenset:
    """Kuratowski ordered pair <a, b> = {{a}, {a, b}}."""
    return frozenset({frozenset({a}), frozenset({a, b})})


def uprod(A: set, B: set) -> set:
    return {upair(a, b) for a in A for b in B}


def oprod(A: set, B: set) -> set:
    return {kpair(a, b) for a in A for b in B}


def verify_hf_branching_and_grids() -> dict[str, int]:
    """Verify lem:branching, lem:hfaddresses, lem:eqbits, lem:successor, app:twobit & app:carry."""
    # Build n=1 (k=2) and n=2 (k=4) literal HF branching models using distinct von Neumann ordinals as tags
    ord_cache = [hf_ordinal(i) for i in range(12)]
    branch_checks = 0
    eqbits_checks = 0
    succ_checks = 0

    for n in (1, 2):
        k = 2 * n
        L = {hf_ordinal(0)}
        B_sets: list[set] = []
        tag_offset = 3
        for stage in range(k):
            t0 = {ord_cache[tag_offset]}
            t1 = {ord_cache[tag_offset + 1]}
            tag_offset += 2
            assert L.isdisjoint(t0) and L.isdisjoint(t1) and t0.isdisjoint(t1)
            z0 = uprod(L, t0)
            z1 = uprod(L, t1)
            # Check Lemma lem:branching identities on sample subsets when n=1
            if n == 1:
                subs = [set(), L]
                if len(L) >= 2:
                    lst = list(L)
                    subs.extend([{lst[0]}, {lst[1]}])
                for A in subs:
                    for B in subs:
                        assert uprod(A | B, t0) == uprod(A, t0) | uprod(B, t0)
                        assert uprod(A & B, t0) == uprod(A, t0) & uprod(B, t0)
                        assert uprod(A - B, t0) == uprod(A, t0) - uprod(B, t0)
                        assert uprod(A, t0).isdisjoint(uprod(B, t1))
                        branch_checks += 1
            L_next = z0 | z1
            new_B = [uprod(bh, t0) | uprod(bh, t1) for bh in B_sets]
            new_B.append(z1)
            B_sets = new_B
            L = L_next

        G = L
        assert len(G) == (1 << k)
        # Verify Kuratowski pair rank identity eq:kuratowski on grid pairs (n=1)
        if n == 1:
            g_lst = sorted(G, key=lambda z: sorted(hf_rank(e) for e in z))
            for a in g_lst:
                for b in g_lst:
                    assert hf_rank(kpair(a, b)) == max(hf_rank(a), hf_rank(b)) + 2

        # Compute address profiles beta(p), x(p), y(p) for all p in G
        def addr_of(p) -> tuple[int, ...]:
            return tuple(1 if p in B_sets[j] else 0 for j in range(k))

        def xy_of(p) -> tuple[int, int]:
            b = addr_of(p)
            x_val = sum((1 << j) * b[j] for j in range(n))
            y_val = sum((1 << j) * b[n + j] for j in range(n))
            return x_val, y_val

        assert {xy_of(p) for p in G} == {(xv, yv) for xv in range(1 << n) for yv in range(1 << n)}

        # Verify lem:eqbits for all j in [1..k] and pairs {p, q} in G
        B_bar = [G - bj for bj in B_sets]
        Q_j = [uprod(B_sets[j], B_sets[j]) | uprod(B_bar[j], B_bar[j]) for j in range(k)]
        for J_size in (0, 1, 2):
            for J in itertools.combinations(range(k), J_size):
                Q_J = uprod(G, G) if not J else set.intersection(*(Q_j[j] for j in J))
                for p in G:
                    ap = addr_of(p)
                    for q in G:
                        aq = addr_of(q)
                        assert (upair(p, q) in Q_J) == all(ap[j] == aq[j] for j in J)
                        eqbits_checks += 1

        # Verify lem:successor (app:twobit & app:carry) across ALL pivots i = 1..2n
        for i in range(k):
            I_i = list(range(0, i)) if i < n else list(range(n, i))
            S_i = set(B_bar[i])
            D_i = set(B_sets[i])
            for j in I_i:
                S_i &= B_sets[j]
                D_i &= B_bar[j]
            assert S_i.isdisjoint(D_i)
            J_i = (list(range(i + 1, n)) + list(range(n, 2 * n))) if i < n else (list(range(0, n)) + list(range(i + 1, 2 * n)))
            Q_Ji = uprod(G, G) if not J_i else set.intersection(*(Q_j[j] for j in J_i))
            R_i = uprod(S_i, D_i) & Q_Ji

            for p in G:
                xp, yp = xy_of(p)
                for q in G:
                    xq, yq = xy_of(q)
                    expected_pq = (p in S_i and q in D_i and ((xq == xp + 1 and yq == yp) if i < n else (xq == xp and yq == yp + 1)))
                    expected_qp = (q in S_i and p in D_i and ((xp == xq + 1 and yp == yq) if i < n else (xp == xq and yp == yq + 1)))
                    assert not (expected_pq and expected_qp)
                    assert (upair(p, q) in R_i) == (expected_pq or expected_qp)
                    succ_checks += 1

        # App. twobit checkerboard vs invalid all-A coloring test on n=1
        if n == 1:
            C_A = {p for p in G if (xy_of(p)[0] + xy_of(p)[1]) % 2 == 0}
            C_B = G - C_A
            S_1, D_1, Q_2 = B_bar[0], B_sets[0], Q_j[1]
            # Forbidden (A, A) horizontal constraint empty on checkerboard, non-empty on all-A!
            assert (uprod(S_1 & C_A, D_1 & C_A) & Q_2) == set()
            assert (uprod(S_1 & G, D_1 & G) & Q_2) != set()

    return {
        "branch_checks": branch_checks,
        "eqbits_checks": eqbits_checks,
        "successor_checks": succ_checks,
    }


def solve_certificate(
    vars_list: list[str],
    union_eqs: list[tuple[str, str, str]],
    diff_eqs: list[tuple[str, str, str]],
    prod_eqs: list[tuple[str, str, str]],
    diseqs: list[tuple[str, str]],
    P: set[tuple[int, ...]],
) -> tuple[bool, bool, dict[tuple[tuple[int, ...], tuple[int, ...]], set[tuple[int, ...]]], list[tuple[int, ...]] | None]:
    """Deterministically evaluate Prop. prop:canonicaltargets + Accessibility + Greedy Weak Order."""
    idx = {v: i for i, v in enumerate(vars_list)}
    lhs_prod_vars = {x for x, _, _ in prod_eqs}

    # Condition (i): Boolean equations + disequalities
    for p in P:
        if all(b == 0 for b in p):
            return False, False, {}, None
        for x, y, z in union_eqs:
            if p[idx[x]] != (p[idx[y]] | p[idx[z]]):
                return False, False, {}, None
        for x, y, z in diff_eqs:
            if p[idx[x]] != (p[idx[y]] & (1 ^ p[idx[z]])):
                return False, False, {}, None
    for x, y in diseqs:
        if not any(p[idx[x]] != p[idx[y]] for p in P):
            return False, False, {}, None

    # Sources S(P): all lhs product vars are 0
    S_P = {p for p in P if all(p[idx[x]] == 0 for x in lhs_prod_vars)}
    # Active nodes N(P) and canonical targets T*(p, q)
    N_P: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    T_star: dict[tuple[tuple[int, ...], tuple[int, ...]], set[tuple[int, ...]]] = {}
    for p in P:
        for q in P:
            if any(p[idx[y]] & q[idx[z]] for _, y, z in prod_eqs):
                N_P.add((p, q))
                t_set = {
                    r for r in P
                    if all(r[idx[x]] == (p[idx[y]] & q[idx[z]]) for x, y, z in prod_eqs)
                }
                if not t_set:
                    return False, False, {}, None
                T_star[(p, q)] = t_set

    # Condition (iii): Accessibility closure starting from S(P)
    C = set(S_P)
    changed = True
    while changed:
        changed = False
        for (p, q), t_set in T_star.items():
            if p in C and q in C and not t_set.issubset(C):
                C |= t_set
                changed = True
    if C != P:
        return False, False, T_star, None

    # Greedy weak-order recognition (Proposition prop:weakrecognition)
    A: set[tuple[int, ...]] = set()
    order_desc: list[tuple[int, ...]] = []
    while len(A) < len(P):
        eligible = None
        for p in sorted(P - A):
            ok = True
            for (u, v), t_set in T_star.items():
                if (u == p or v == p) and t_set.isdisjoint(A):
                    ok = False
                    break
            if ok:
                eligible = p
                break
        if eligible is None:
            return True, False, T_star, None
        A.add(eligible)
        order_desc.append(eligible)
    order_asc = list(reversed(order_desc))
    # Verify Eq. (eq:weakorder) on returned order
    pos = {p: i for i, p in enumerate(order_asc)}
    for (p, q), t_set in T_star.items():
        assert max(pos[p], pos[q]) < max(pos[r] for r in t_set)
    return True, True, T_star, order_asc


def verify_certificate_examples_and_multiplicity() -> dict[str, int]:
    """Verify ex:simplecert, ex:multitarget, ex:noaccess, ex:ordinaryonly, and prop:targetmultiplicity."""
    # 1. ex:simplecert: x = y x z
    ord_ok, hf_ok, t1, _ = solve_certificate(
        ["x", "y", "z"], [], [], [("x", "y", "z")], [("x", "y")],
        {(0, 1, 0), (0, 0, 1), (1, 0, 0)},
    )
    assert ord_ok and hf_ok

    # 2. ex:multitarget: x = y x z with self-target cycle gamma in T(gamma, beta) = {gamma, delta}
    alpha = (0, 1, 0)
    beta = (0, 0, 1)
    gamma = (1, 1, 0)
    delta = (1, 0, 0)
    ord_ok, hf_ok, t2, order = solve_certificate(
        ["x", "y", "z"], [], [], [("x", "y", "z")], [],
        {alpha, beta, gamma, delta},
    )
    assert ord_ok and hf_ok
    assert t2[(alpha, beta)] == {gamma, delta} or gamma in t2[(gamma, beta)]
    assert t2[(gamma, beta)] == {gamma, delta}

    # 3. ex:noaccess: x = x x x, z = z \ z, x != z -> blocked by accessibility -> UNSAT!
    ord_ok, hf_ok, _, _ = solve_certificate(
        ["x", "z"], [], [("z", "z", "z")], [("x", "x", "x")], [("x", "z")],
        {(1, 0)},
    )
    assert not ord_ok and not hf_ok

    # 4. ex:ordinaryonly: Eq. (eq:ordinaryonly) -> ordinary SAT, NO finite/HF model!
    ord_ok, hf_ok, _, _ = solve_certificate(
        ["x", "y", "z", "w", "v"],
        [("y", "w", "x")],
        [("w", "w", "x"), ("v", "v", "v")],
        [("x", "y", "z")],
        [("w", "v"), ("z", "v")],
        {(0, 1, 0, 1, 0), (0, 0, 1, 0, 0), (1, 1, 0, 0, 0)},
    )
    assert ord_ok and not hf_ok

    # 5. prop:targetmultiplicity for k = 2, 3, 4, 5: forced |T*(p, q)| == k
    mult_checks = 0
    for k in (2, 3, 4, 5):
        u_vars = [f"u{i}" for i in range(1, k + 1)]
        a_vars = [f"a{i}" for i in range(2, k)]  # a2..a_{k-1}
        vars_k = ["x", "y", "z", "e"] + u_vars + a_vars
        unions = []
        if k == 2:
            unions.append(("x", "u1", "u2"))
        else:
            unions.append(("a2", "u1", "u2"))
            for i in range(3, k):
                unions.append((f"a{i}", f"a{i - 1}", f"u{i}"))
            unions.append(("x", f"a{k - 1}", f"u{k}"))
        diffs = [("y", "y", "x"), ("z", "z", "x"), ("y", "y", "z"), ("e", "e", "e")]
        for i in range(1, k + 1):
            for j in range(i + 1, k + 1):
                diffs.append((f"u{i}", f"u{i}", f"u{j}"))
        prods = [("x", "y", "z")]
        diseqs = [(f"u{i}", "e") for i in range(1, k + 1)]
        # Build exact minimal profile set P with p_y, q_z, and r_1..r_k
        idx = {v: i for i, v in enumerate(vars_k)}
        def make_prof(active: set[str]) -> tuple[int, ...]:
            return tuple(1 if v in active else 0 for v in vars_k)
        p_prof = make_prof({"y"})
        q_prof = make_prof({"z"})
        r_profs = []
        for i in range(1, k + 1):
            act = {"x", f"u{i}"}
            for m in range(2, k):
                if m >= i:
                    act.add(f"a{m}")
            r_profs.append(make_prof(act))
        P_k = {p_prof, q_prof} | set(r_profs)
        ord_ok, hf_ok, tk, _ = solve_certificate(vars_k, unions, diffs, prods, diseqs, P_k)
        assert ord_ok and hf_ok
        assert len(tk[(p_prof, q_prof)]) == k
        mult_checks += 1

    return {"certificate_examples": 4, "multiplicity_witnesses_k2_to_5": mult_checks}


def main() -> None:
    grids = verify_hf_branching_and_grids()
    certs = verify_certificate_examples_and_multiplicity()

    cert = {
        "arxiv_id": "2611.38720",
        "title": "Cartesian Products in Boolean Set Theory: NEXPTIME-Completeness of Satisfiability",
        "hf_branching_grids": grids,
        "ordered_certificates": certs,
    }
    raw = (json.dumps(cert, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    Path(__file__).with_name("bst_cartesian_nexptime_cert.json").write_bytes(raw)
    cert_sha256 = hashlib.sha256(raw).hexdigest()

    print(f"HF_GRIDS: {grids}")
    print(f"CERTIFICATES: {certs}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
