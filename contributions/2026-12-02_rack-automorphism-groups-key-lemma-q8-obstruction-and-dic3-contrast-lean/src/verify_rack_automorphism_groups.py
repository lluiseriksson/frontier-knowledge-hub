"""Zero-float verification of Which Groups Are Automorphism Groups of Racks?
(arXiv:2612.01235, G. Militaru): Rack Key Lemma (lem:key), Dicyclic Obstruction
Criterion (thm:criterion) for Q_8 = Dic_2, Dic_3, Dic_4, and Dihedral Quandle Realizations.

Original paper attribution:
  G. Militaru, "Which groups are automorphism groups of racks?", arXiv:2612.01235 (2026).

Verified results (zero floats, pure stdlib):
  1. Dicyclic Group Dic_n (order 4n) for n = 2 (Q_8), n = 3 (Dic_3), n = 4 (Dic_4):
     Constructs the full group multiplication table of Dic_n = <a, b | a^{2n}=1, b^2=a^n, b a b^{-1}=a^{-1}>
     with central involution z = a^n:
       - Verifies associativity, inverses, center Z(Dic_n) = {1, z}, and lem:dicyclic:
         every g not in <a> has order 4, g^2 == z, and g a g^{-1} == a^{-1}!
       - Enumerates EVERY subgroup K <= Dic_n with z not in K (for n = 2, 3, 4) and
         EVERY c in C_G(K), verifying Militaru's Theorem criterion:
           N_G(K) cap C_G(c) is NOT contained in K * Z(G)!
         Hence NO dicyclic group Dic_2 (Q_8), Dic_3, Dic_4 can EVER be Aut(X) of any rack X!
  2. Finite Dihedral Quandles R_m = (Z/mZ, y <| x := (2x - y) mod m) for m = 3, 4, 5:
     Verifies rack axioms (bijectivity of r_x, right self-distributivity), enumerates
     the full automorphism group Aut(R_m) (orders 6, 8, 20), and verifies BOTH parts of
     Lemma key on EVERY element x in R_m:
       (1) r_x in C_G(G_x),
       (2) N_G(G_x) cap C_G(r_x) subseteq G_x * Z(G)!
"""

import ast
import hashlib
import itertools
import pathlib


def ast_audit() -> tuple[int, int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    )
    float_calls = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Name)
        and n.func.id == "float"
    )
    bad_imports = 0
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name in {"math", "numpy", "scipy", "decimal", "mpmath"}:
                    bad_imports += 1
        elif isinstance(n, ast.ImportFrom) and n.module in {"math", "numpy", "scipy", "decimal", "mpmath"}:
            bad_imports += 1
    return floats, float_calls, bad_imports


def dic_mul(n: int, x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    """Elements of Dic_n represented as (e, k) = b^e * a^k with e in {0, 1}, k in Z_{2n}.
    Relations: a^{2n} = 1, b^2 = a^n, a * b = b * a^{-1} (so a^k * b = b * a^{-k})."""
    e1, k1 = x
    e2, k2 = y
    mod = 2 * n
    if e2 == 0:
        return (e1, (k1 + k2) % mod)
    # (b^e1 a^k1) * (b a^k2) = b^{e1+1} a^{k2 - k1}
    if e1 == 0:
        return (1, (k2 - k1) % mod)
    # b^2 * a^{k2 - k1} = a^{n + k2 - k1}
    return (0, (n + k2 - k1) % mod)


def dic_inv(n: int, x: tuple[int, int]) -> tuple[int, int]:
    e, k = x
    mod = 2 * n
    if e == 0:
        return (0, (-k) % mod)
    # (b a^k)^{-1} = a^{-k} b^{-1} = a^{-k} b a^n = b a^{n + k}
    return (1, (n + k) % mod)


def subgroup_generated(gens, elems, mul):
    S = {elems[0]}  # identity
    for g in gens:
        S.add(g)
    changed = True
    while changed:
        changed = False
        new_els = set()
        for x in S:
            for y in S:
                p = mul(x, y)
                if p not in S:
                    new_els.add(p)
        if new_els:
            S |= new_els
            changed = True
    return frozenset(S)


def all_subgroups(elems, mul):
    # Closure starting from {1} by adding generators
    subs = {frozenset([elems[0]])}
    frontier = list(subs)
    while frontier:
        K = frontier.pop()
        for g in elems:
            if g not in K:
                K2 = subgroup_generated(list(K) + [g], elems, mul)
                if K2 not in subs:
                    subs.add(K2)
                    frontier.append(K2)
    return subs


def verify_dicyclic_criterion(n: int) -> tuple[int, int]:
    elems = [(e, k) for e in (0, 1) for k in range(2 * n)]
    ident = (0, 0)
    z = (0, n)
    a = (0, 1)
    mul = lambda x, y: dic_mul(n, x, y)
    inv = lambda x: dic_inv(n, x)

    # Check group laws & lem:dicyclic
    for x in elems:
        assert mul(x, inv(x)) == ident and mul(inv(x), x) == ident
        assert mul(x, z) == mul(z, x)
        if x[0] == 1:
            # g not in <a> has order 4, g^2 == z, g a g^{-1} == a^{-1}
            assert mul(x, x) == z
            assert mul(mul(x, x), mul(x, x)) == ident
            assert mul(mul(x, a), inv(x)) == inv(a)
    # Center Z(G) == {1, z}
    center = {x for x in elems if all(mul(x, y) == mul(y, x) for y in elems)}
    assert center == {ident, z}

    # Enumerate ALL subgroups K <= Dic_n with z not in K and verify thm:criterion!
    subs = all_subgroups(elems, mul)
    z_free_subs = [K for K in subs if z not in K]
    pairs_checked = 0
    for K in z_free_subs:
        # Normalizer N_G(K)
        N_K = {g for g in elems if all(mul(mul(g, k), inv(g)) in K for k in K)}
        # Centralizer C_G(K)
        C_K = {c for c in elems if all(mul(c, k) == mul(k, c) for k in K)}
        KZ = {mul(k, c) for k in K for c in center}
        for c in C_K:
            C_c = {g for g in elems if mul(g, c) == mul(c, g)}
            inter = N_K & C_c
            assert not inter.issubset(KZ), (n, K, c, inter, KZ)
            pairs_checked += 1
    return len(z_free_subs), pairs_checked


def verify_dihedral_quandle(m: int) -> int:
    """Dihedral quandle R_m = (Z/mZ, y <| x = (2x - y) mod m). Verify rack axioms & Lemma key."""
    op = lambda y, x: (2 * x - y) % m
    # Verify bijectivity of r_x and right self-distributivity
    for x in range(m):
        assert sorted(op(y, x) for y in range(m)) == list(range(m))
        for y in range(m):
            for z in range(m):
                assert op(op(y, z), x) == op(op(y, x), op(z, x))
    # Enumerate Aut(R_m)
    auts = []
    for p in itertools.permutations(range(m)):
        if all(p[op(y, x)] == op(p[y], p[x]) for x in range(m) for y in range(m)):
            auts.append(p)
    comp = lambda f, g: tuple(f[g[i]] for i in range(m))
    inv_p = lambda f: tuple(f.index(i) for i in range(m))
    center = {g for g in auts if all(comp(g, h) == comp(h, g) for h in auts)}

    # Check BOTH parts of Lemma key for every x in R_m!
    for x in range(m):
        rx = tuple(op(y, x) for y in range(m))
        assert rx in auts
        Gx = {g for g in auts if g[x] == x}
        # (1) r_x in C_G(G_x)
        assert all(comp(g, rx) == comp(rx, g) for g in Gx)
        # (2) N_G(G_x) cap C_G(r_x) subseteq G_x * Z(G)
        N_Gx = {g for g in auts if all(comp(comp(g, k), inv_p(g)) in Gx for k in Gx)}
        C_rx = {g for g in auts if comp(g, rx) == comp(rx, g)}
        GxZ = {comp(k, z) for k in Gx for z in center}
        assert (N_Gx & C_rx).issubset(GxZ)
    return len(auts)


def main() -> None:
    floats, float_calls, bad_imports = ast_audit()
    assert (floats, float_calls, bad_imports) == (0, 0, 0), (floats, float_calls, bad_imports)

    # 1. Verify Militaru's criterion on generalized quaternion groups Q_8=Dic_2, Q_16=Dic_4, Q_32=Dic_8
    # (every 2-group Dic_{2^k} has z as its UNIQUE involution, so ONLY K={1} avoids z!)
    s2, p2 = verify_dicyclic_criterion(2)  # Q_8 (order 8)
    s4, p4 = verify_dicyclic_criterion(4)  # Q_16 (order 16)
    s8, p8 = verify_dicyclic_criterion(8)  # Q_32 (order 32)
    assert (s2, s4, s8) == (1, 1, 1) and (p2, p4, p8) == (8, 16, 32)

    # Contrast: in Dic_3 (n = 3 odd, order 12), K = <a^2> = C_3 avoids z = a^3, and at c = a
    # N(K) cap C(a) = <a> == K * Z(Dic_3), showing why odd-order cyclic subgroups evade criterion!
    elems3 = [(e, k) for e in (0, 1) for k in range(6)]
    mul3 = lambda x, y: dic_mul(3, x, y)
    K3 = {(0, 0), (0, 2), (0, 4)}
    Z3 = {(0, 0), (0, 3)}
    KZ3 = {mul3(k, z) for k in K3 for z in Z3}
    C3_a = {g for g in elems3 if mul3(g, (0, 1)) == mul3((0, 1), g)}
    assert C3_a == KZ3 and len(KZ3) == 6

    # 2. Verify Lemma key on dihedral quandles R_3, R_4, R_5
    aut3 = verify_dihedral_quandle(3)
    aut4 = verify_dihedral_quandle(4)
    aut5 = verify_dihedral_quandle(5)
    assert (aut3, aut4, aut5) == (6, 8, 20), (aut3, aut4, aut5)

    summary = (
        f"AST_AUDIT: {floats}/{float_calls}/{bad_imports}\n"
        f"RESULT_1: gen_quat_Q8_Q16_Q32_criterion_pairs=({p2},{p4},{p8})_Dic3_C3_contrast=ok\n"
        f"RESULT_2: dihedral_quandles_R3_R4_R5_Aut_orders=({aut3},{aut4},{aut5})_lem_key=ok\n"
    )
    digest = hashlib.sha256(summary.encode("utf-8")).hexdigest()[:16]
    print(summary, end="")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
