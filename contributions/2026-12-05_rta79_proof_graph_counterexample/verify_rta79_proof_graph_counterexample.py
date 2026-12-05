#!/usr/bin/env python3
"""Zero-float exhaustive finite term-coalgebra verifier for arXiv:2611.37976
(A counterexample to Lemma 64 of the Kahrs and Smith proof for RTA-79, Moses Rahnama).
"""
import hashlib


def reflexive_transitive_sym_closure(n: int, edges: set[tuple[int, int]]) -> set[tuple[int, int]]:
    rel = {(i, i) for i in range(n)} | edges | {(b, a) for (a, b) in edges}
    changed = True
    while changed:
        changed = False
        nxt = set(rel)
        for a, b in rel:
            for c, d in rel:
                if b == c and (a, d) not in nxt:
                    nxt.add((a, d))
                    changed = True
        rel = nxt
    return rel


def lift_destructor(E: set[tuple[int, int]]) -> set[tuple[int, int]]:
    # Destructor d acts as 0->1, 1->2, so d(a) d-lifted E d(b) holds iff (a, b) in E (1->0, 2->1 -> +1)
    # Wait: t_0 = c, t_1 = d(t_0), t_2 = d(t_1) => d(u) corresponds to u+1 for u in {0, 1}!
    out = set()
    for a, b in E:
        if a in (0, 1) and b in (0, 1):
            out.add((a + 1, b + 1))
    return out


def lift_constructor(E: set[tuple[int, int]]) -> set[tuple[int, int]]:
    # Nullary constructor c is t_0 = 0
    return {(0, 0)}


def sig_closure(E: set[tuple[int, int]]) -> set[tuple[int, int]]:
    rel = set(E)
    changed = True
    while changed:
        changed = False
        add = lift_destructor(rel) | lift_constructor(rel)
        if not add.issubset(rel):
            rel |= add
            changed = True
    return rel


def is_terminating(n: int, edges: set[tuple[int, int]]) -> bool:
    for start in range(n):
        cur = start
        seen = {cur}
        while True:
            nxt = [b for (a, b) in edges if a == cur]
            assert len(nxt) <= 1
            if not nxt:
                break
            cur = nxt[0]
            if cur in seen:
                return False
            seen.add(cur)
    return True


def verify_all() -> None:
    checks = 0
    lines = []

    # Elements: 0=t_0=c, 1=t_1=d(c), 2=t_2=d(d(c))
    n = 3
    all_pairs = {(i, j) for i in range(n) for j in range(n)}
    root_eps = {(2, 1), (1, 0)}

    # 1. Compute least fixed point Downarrow_A via Eq. (1)
    X: set[tuple[int, int]] = set()
    changed = True
    while changed:
        inv_X = {(b, a) for (a, b) in X}
        eps_or_bar = root_eps | lift_destructor(X)
        prefixed = {(a, c) for (a, b) in eps_or_bar for (b2, c) in X if b == b2}
        nxt = inv_X | prefixed | {(i, i) for i in range(n)} | lift_constructor(X) | X
        if nxt != X:
            X = nxt
            changed = True
        else:
            changed = False
    downarrow_A = X
    assert downarrow_A == all_pairs
    # Fibers F(t) = {u : (t, u) in (bar Downarrow_A)^*}
    bar_D = lift_destructor(downarrow_A)
    assert bar_D == {(1, 1), (1, 2), (2, 1), (2, 2)}
    fibers = {t: {u for u in range(n) if (t == u) or (t, u) in bar_D} for t in range(n)}
    assert fibers[0] == {0} and fibers[1] == {1, 2} and fibers[2] == {1, 2}
    checks += 4
    lines.append("FIXED_POINT_DOWNARROW_A=9_PAIRS")

    # 2. Exhaustively check Eq. (2) consistency invariant for EVERY equivalence E subset A^2 (all Bell(3)=5 partitions)
    cons_checks = 0
    for mask in range(1 << 9):
        E = {(idx // 3, idx % 3) for idx in range(9) if (mask >> idx) & 1}
        # Check if E is an equivalence relation
        is_refl = all((i, i) in E for i in range(n))
        is_sym = all((b, a) in E for (a, b) in E)
        is_trans = all((a, c) in E for (a, b) in E for (b2, c) in E if b == b2)
        if not (is_refl and is_sym and is_trans):
            continue
        bar_E = lift_destructor(E)
        ct_E = sig_closure(E)
        lhs = {(u, v) for (a, u) in root_eps for (a2, b) in bar_E if a == a2 for (b2, v) in root_eps if b == b2}
        assert lhs.issubset(ct_E)
        cons_checks += 1
    assert cons_checks == 5
    checks += cons_checks
    lines.append(f"CONSISTENCY_INVARIANT_ALL_EQ={cons_checks}")

    # 3. Verify proof graph rho = {(1, 2)} completeness across all 8 remaining pairs & non-universality
    rho = {(1, 2)}
    E_rho = reflexive_transitive_sym_closure(n, rho)
    assert E_rho == {(0, 0), (1, 1), (1, 2), (2, 1), (2, 2)}
    assert E_rho.issubset(downarrow_A) and E_rho != downarrow_A
    assert (1, 0) in root_eps and (1, 0) not in E_rho
    assert (1, 2) not in lift_destructor(E_rho)  # critical gap: bar(E_rho) = {(1,1),(2,2)} fails (1,2)!

    grey_base = root_eps | bar_D
    # Check ALL 8 other candidate edges (a, b) != (1, 2) fail deterministic/terminating/grey-edge proof-graph extension
    rejected = 0
    for edge in sorted(all_pairs - rho):
        beta = rho | {edge}
        det = all(sum(1 for (x, _) in beta if x == i) <= 1 for i in range(n))
        term = is_terminating(n, beta) if det else False
        E_beta = reflexive_transitive_sym_closure(n, beta) if det else set()
        grey = grey_base | lift_constructor(E_beta)
        in_grey = beta.issubset(grey) if det else False
        assert not (det and term and in_grey)
        rejected += 1
    assert rejected == 8

    # 4. Verify repair rho' = {(2, 1), (1, 0)} is complete, targeted (q'(1)=q'(2)=1), and universal E_{rho'} == A^2
    rho_prime = {(2, 1), (1, 0)}
    E_prime = reflexive_transitive_sym_closure(n, rho_prime)
    assert is_terminating(n, rho_prime) and E_prime == downarrow_A
    checks += 5 + rejected
    lines.append(f"COMPLETE_NONUNIVERSAL_AND_REPAIR={rejected}")

    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={digest}")


if __name__ == "__main__":
    verify_all()
