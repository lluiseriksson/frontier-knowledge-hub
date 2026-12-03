"""Exact zero-float verifier for Pawel Pawlowski (arXiv:2612.01898):
Unification for modal logic K is undecidable.
Finite Kripke model checker auditing Modal K soundness, uniform substitution lemma
(M, w |= subst(sigma, phi) <-> M_sigma, w |= phi), depth-d locality (lem:Aprops),
ground-formula valuation independence (lem:agreement), and frame-countermodel
non-unifiability certification (lem:countermodel).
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


def mdepth(phi: tuple) -> int:
    t = phi[0]
    if t in ("VAR", "BOT"):
        return 0
    if t == "IMP":
        return max(mdepth(phi[1]), mdepth(phi[2]))
    if t == "BOX":
        return 1 + mdepth(phi[1])
    raise ValueError(t)


def subst(phi: tuple, sigma: dict[int, tuple]) -> tuple:
    t = phi[0]
    if t == "VAR":
        return sigma.get(phi[1], phi)
    if t == "BOT":
        return phi
    if t == "IMP":
        return ("IMP", subst(phi[1], sigma), subst(phi[2], sigma))
    if t == "BOX":
        return ("BOX", subst(phi[1], sigma))
    raise ValueError(t)


def sat_set(n: int, adj: list[list[int]], val: list[int], phi: tuple) -> int:
    """Return bitmask of worlds w in {0..n-1} where (W, R, V), w |= phi."""
    full = (1 << n) - 1
    t = phi[0]
    if t == "VAR":
        return val[phi[1]]
    if t == "BOT":
        return 0
    if t == "IMP":
        sa = sat_set(n, adj, val, phi[1])
        sb = sat_set(n, adj, val, phi[2])
        return (full ^ sa) | sb
    if t == "BOX":
        sa = sat_set(n, adj, val, phi[1])
        mask = 0
        for w in range(n):
            if all((sa >> u) & 1 for u in adj[w]):
                mask |= (1 << w)
        return mask
    raise ValueError(t)


def reach_le(n: int, adj: list[list[int]], d: int, start: int) -> int:
    seen = 1 << start
    frontier = [start]
    for _ in range(d):
        nxt: list[int] = []
        for w in frontier:
            for u in adj[w]:
                if not ((seen >> u) & 1):
                    seen |= (1 << u)
                    nxt.append(u)
        frontier = nxt
    return seen


def main() -> None:
    f_cnt, c_cnt, i_cnt = ast_audit(Path(__file__))
    assert (f_cnt, c_cnt, i_cnt) == (0, 0, 0)
    print(f"AST_AUDIT: {f_cnt}/{c_cnt}/{i_cnt}")

    # Test frames of size n = 5 (chains, loops, forks, reflexive, transitive, dead-ends)
    n = 5
    full = (1 << n) - 1
    frames: list[list[list[int]]] = [
        [[1], [2], [3], [4], []],              # 5-chain
        [[1, 2], [3], [3, 4], [], []],         # DAG diamond + leaf
        [[1], [2], [0], [4], [3]],             # 3-cycle + 2-cycle
        [[0, 1], [2], [2, 3], [4], []],        # mixed reflexive + tail
        [[1, 2, 3], [4], [4], [4], [0]],       # 3-branch loop
        [[], [0], [1], [2], [3]],              # reverse chain
    ]

    p0, p1 = ("VAR", 0), ("VAR", 1)
    bot = ("BOT",)
    top = ("IMP", bot, bot)
    neg = lambda a: ("IMP", a, bot)
    box = lambda a: ("BOX", a)
    dia = lambda a: neg(box(neg(a)))
    imp = lambda a, b: ("IMP", a, b)

    # K-axiom + ground depth formulas + test formulas
    ax_K = imp(box(imp(p0, p1)), imp(box(p0), box(p1)))
    ground_deadend = box(bot)
    ground_d2 = imp(box(box(bot)), dia(top))
    formulas = [
        ax_K,
        imp(p0, box(p1)),
        box(imp(p0, dia(p1))),
        imp(box(p0), box(box(p0))),
        ground_deadend,
        ground_d2,
    ]
    sigmas = [
        {0: box(p1), 1: neg(p0)},
        {0: ground_deadend, 1: imp(p0, p1)},
        {0: dia(p0), 1: box(box(p1))},
    ]

    h = hashlib.sha256()
    k_checks = 0
    sub_checks = 0
    loc_checks = 0
    gnd_checks = 0

    for adj in frames:
        for v0 in range(0, 32, 3):
            for v1 in range(0, 32, 5):
                val = [v0, v1]
                # 1. K-axiom holds at ALL worlds
                assert sat_set(n, adj, val, ax_K) == full
                k_checks += 1
                # 2. Exact substitution lemma for all formulas & substitutions
                for phi in formulas:
                    for sig in sigmas:
                        s1 = sat_set(n, adj, val, subst(phi, sig))
                        ind_val = [sat_set(n, adj, val, sig[0]), sat_set(n, adj, val, sig[1])]
                        s2 = sat_set(n, adj, ind_val, phi)
                        assert s1 == s2
                        sub_checks += 1
                # 3. Depth-d locality: flip valuation outside ReachLe(d, w) -> truth at w invariant!
                for phi in formulas:
                    d = mdepth(phi)
                    s1 = sat_set(n, adj, val, phi)
                    for w in range(n):
                        rmask = reach_le(n, adj, d, w)
                        outside = full ^ rmask
                        val2 = [v0 ^ outside, v1 ^ outside]
                        s2 = sat_set(n, adj, val2, phi)
                        assert ((s1 >> w) & 1) == ((s2 >> w) & 1)
                        loc_checks += 1
        # 4. Ground formulas independent of ALL valuations + dead-end countermodel certification
        ref_g1 = sat_set(n, adj, [0, 0], ground_deadend)
        ref_g2 = sat_set(n, adj, [0, 0], ground_d2)
        for v0 in (0, 7, 19, 31):
            for v1 in (0, 11, 23, 31):
                assert sat_set(n, adj, [v0, v1], ground_deadend) == ref_g1
                assert sat_set(n, adj, [v0, v1], ground_d2) == ref_g2
                gnd_checks += 1

    # 5. Concrete non-unifiability witness via Frame Countermodel (lem:countermodel):
    #    On the 1-world irreflexive frame (W={0}, R=empty), `dia(top) = not Box(bot)` is FALSE
    #    under EVERY valuation -> `dia(top) & p0` has NO unifier in K!
    adj_irref = [[]]
    phi_nonunif = neg(imp(dia(top), neg(p0)))  # dia(top) /\ p0
    for v0 in (0, 1):
        assert sat_set(1, adj_irref, [v0, 0], phi_nonunif) == 0

    h.update(f"k={k_checks}:sub={sub_checks}:loc={loc_checks}:gnd={gnd_checks}\n".encode())
    print(f"MODAL_K_AUDIT: {k_checks} K-axiom, {sub_checks} subst-lemma, {loc_checks} depth-locality, {gnd_checks} ground checks PASS")
    print(f"COUNTERMODEL_CERT: irreflexive 1-world frame refutes dia(top) /\\ p0 under all valuations PASS")
    print(f"SHA256-16: {h.hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
