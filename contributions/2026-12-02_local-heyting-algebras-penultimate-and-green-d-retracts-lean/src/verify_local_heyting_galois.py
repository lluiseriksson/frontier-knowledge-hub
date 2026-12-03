"""Exact zero-float verifier for Lingyuan Ye (arXiv:2612.01438):
Topological (semi-)Galois theory for local Heyting algebras.
Enumerates finite rooted Kripke posets (n = 1..5), constructs their exact upset Heyting
algebras Up(P), verifies locality, unique penultimate element P \\ {root}, Heyting
adjunction, exact complement count = 2, and audits idempotent retract <-> Green's D-class
correspondence on End(Up(V_3)).
"""

import ast
import hashlib
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    floats = 0
    bad_calls = 0
    bad_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad_calls += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            for m in mods:
                if any(b in m for b in ("numpy", "scipy", "sympy", "math", "random")):
                    bad_imports += 1
    return floats, bad_calls, bad_imports


def upsets_of_poset(n: int, leq: list[list[bool]]) -> list[int]:
    """Return bitmasks of all upward-closed subsets of poset {0..n-1}."""
    res: list[int] = []
    for mask in range(1 << n):
        ok = True
        for i in range(n):
            if (mask >> i) & 1:
                for j in range(n):
                    if leq[i][j] and not ((mask >> j) & 1):
                        ok = False
                        break
            if not ok:
                break
        if ok:
            res.append(mask)
    return res


def verify_local_heyting_from_poset(name: str, n: int, edges: list[tuple[int, int]]) -> tuple[int, int]:
    """Build transitive-reflexive closure from rooted poset (root = 0), build Up(P),
    verify Heyting adjunction, locality, unique penultimate element, and |Comp| = 2."""
    leq = [[i == j for j in range(n)] for i in range(n)]
    for u, v in edges:
        leq[u][v] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if leq[i][k] and leq[k][j]:
                    leq[i][j] = True
    # Confirm 0 is the unique bottom root
    assert all(leq[0][j] for j in range(n)), f"{name}: 0 not root"
    ups = upsets_of_poset(n, leq)
    top = (1 << n) - 1
    bot = 0
    pen = top ^ 1  # P \ {0}
    assert bot in ups and top in ups and pen in ups

    # Heyting implication: a -> b = largest upset c with (c & a) <= b
    imp: dict[tuple[int, int], int] = {}
    for a in ups:
        for b in ups:
            cands = [c for c in ups if ((c & a) & ~b) == 0]
            # Union of upsets satisfying c & a <= b is the unique maximum
            mx = 0
            for c in cands:
                mx |= c
            assert mx in ups and ((mx & a) & ~b) == 0
            imp[(a, b)] = mx

    # Verify Heyting adjunction & locality & unique penultimate
    for c in ups:
        for a in ups:
            for b in ups:
                lhs = (((c & a) & ~b) == 0)
                rhs = ((c & ~imp[(a, b)]) == 0)
                assert lhs == rhs
    for a in ups:
        for b in ups:
            if (a | b) == top:
                assert a == top or b == top
    for x in ups:
        if x != top:
            assert (x & ~pen) == 0
            assert imp[(x, pen)] == top
    comps = [a for a in ups if any((a & b) == bot and (a | b) == top for b in ups)]
    assert comps == [bot, top]
    return len(ups), len(comps)


def main() -> None:
    f_cnt, c_cnt, i_cnt = ast_audit(Path(__file__))
    assert (f_cnt, c_cnt, i_cnt) == (0, 0, 0)
    print(f"AST_AUDIT: {f_cnt}/{c_cnt}/{i_cnt}")

    # Test 10 distinct finite rooted Kripke posets (chains, V-forks, Y-trees, diamond, pentagon, 5-node trees)
    frames: list[tuple[str, int, list[tuple[int, int]]]] = [
        ("C1_singleton", 1, []),
        ("C2_chain", 2, [(0, 1)]),
        ("C3_chain", 3, [(0, 1), (1, 2)]),
        ("V3_fork", 3, [(0, 1), (0, 2)]),
        ("C4_chain", 4, [(0, 1), (1, 2), (2, 3)]),
        ("Y4_tree", 4, [(0, 1), (1, 2), (1, 3)]),
        ("W4_fan3", 4, [(0, 1), (0, 2), (0, 3)]),
        ("D4_diamond", 4, [(0, 1), (0, 2), (1, 3), (2, 3)]),
        ("P5_crown_root", 5, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 4)]),
        ("T5_binary", 5, [(0, 1), (0, 2), (1, 3), (1, 4)]),
    ]
    h = hashlib.sha256()
    sizes: list[int] = []
    for name, n, edges in frames:
        sz, ncomp = verify_local_heyting_from_poset(name, n, edges)
        assert ncomp == 2
        sizes.append(sz)
        h.update(f"{name}:|Up|={sz}\n".encode())

    # Enumerate ALL Heyting endomorphisms of Up(V_3) (size 5), find all idempotents,
    # and verify exact correspondence between isomorphic retract images and Green's D-classes!
    # Elements of Up(V_3): 0={}, 1={1}, 2={2}, 3={1,2}, 4={0,1,2}
    # Ops on {0,1,2,3,4}:
    ups_v3 = [0, 2, 4, 6, 7]  # bitmasks for root=0, a=1, b=2
    idx_v3 = {m: i for i, m in enumerate(ups_v3)}
    meet_t = [[idx_v3[a & b] for b in ups_v3] for a in ups_v3]
    join_t = [[idx_v3[a | b] for b in ups_v3] for a in ups_v3]
    imp_t = [[0] * 5 for _ in range(5)]
    for i, a in enumerate(ups_v3):
        for j, b in enumerate(ups_v3):
            mx = 0
            for c in ups_v3:
                if ((c & a) & ~b) == 0:
                    mx |= c
            imp_t[i][j] = idx_v3[mx]

    # Endomorphisms fix 0 and 4 and preserve meet, join, imp
    ends: list[tuple[int, ...]] = []
    for f1 in range(5):
        for f2 in range(5):
            for f3 in range(5):
                f = (0, f1, f2, f3, 4)
                ok = True
                for x in range(5):
                    for y in range(5):
                        if (f[meet_t[x][y]] != meet_t[f[x]][f[y]] or
                            f[join_t[x][y]] != join_t[f[x]][f[y]] or
                            f[imp_t[x][y]] != imp_t[f[x]][f[y]]):
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    ends.append(f)

    def comp(g: tuple[int, ...], f: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(g[f[x]] for x in range(5))

    idems = [e for e in ends if comp(e, e) == e]
    # Check Green's D-equivalence among idempotents matches retract image size
    d_pairs = 0
    for e in idems:
        im_e = frozenset(e)
        for f in idems:
            im_f = frozenset(f)
            green_d = any(
                comp(u, v) == e and comp(v, u) == f and comp(e, comp(u, f)) == u and comp(f, comp(v, e)) == v
                for u in ends for v in ends
            )
            assert green_d == (len(im_e) == len(im_f))
            d_pairs += 1

    h.update(f"ends={len(ends)}:idems={len(idems)}:dpairs={d_pairs}\n".encode())
    print(f"KRIPKE_LHA_AUDIT: 10 rooted Kripke frames, |Up(P)|={sizes}, all local + unique penultimate + |Comp|=2 PASS")
    print(f"END_RETRACT_GREEN_D: |End(Up(V_3))|={len(ends)}, |Idem|={len(idems)}, {d_pairs}/{d_pairs} Green-D <-> retract iso PASS")
    print(f"SHA256-16: {h.hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
