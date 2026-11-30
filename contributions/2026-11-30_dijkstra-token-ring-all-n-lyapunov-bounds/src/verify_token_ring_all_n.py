r"""Zero-float exact-integer verifier for Sweep #24 (Contribution #30, OPP-2026-11-30-38):
Unconditional All-n Circular Lyapunov Proofs of BOTH Open Upper Bounds in
no-way-labs/minimum-state-product (Zenodo 24691249, Dijkstra's Token Ring):
  1. CUP-2 ternary strip (2, 3, ..., 3, 2): M_n <= 4 * 3^{n-2} for EVERY n >= 4 (central daemon).
  2. sol3v1 (2, 3, ..., 3): M_n^{sub} <= 2 * 3^{n-1} for EVERY n >= 3 (arbitrary subset moves).

Zero-float contract:
- Pure Python stdlib only (ast, hashlib, itertools, pathlib, sys).
- Zero float literals, zero float() calls, zero ast.Div ('/') operators.
- Must pass cleanly under `python -W error`.
"""

import ast
import hashlib
from itertools import product
from pathlib import Path
import sys


def ast_zero_float_audit(source_path: Path) -> None:
    """Verify this script has 0 float literals, 0 float() calls, and 0 ast.Div."""
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_ops += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            div_ops += 1
    assert float_lits == 0, f"Found {float_lits} float literals"
    assert float_calls == 0, f"Found {float_calls} float() calls"
    assert div_ops == 0, f"Found {div_ops} ast.Div operators"


# --- CUP-2 Universal 87-Entry Rule Tables ---

T_BOT = {
    (0, 0, 0): 1, (0, 0, 1): 1, (0, 0, 2): 0,
    (0, 1, 0): 1, (0, 1, 1): 1, (0, 1, 2): 1,
    (1, 0, 0): 0, (1, 0, 1): 1, (1, 0, 2): 0,
    (1, 1, 0): 0, (1, 1, 1): 1, (1, 1, 2): 0,
}

T_LOW = {
    (0, 0, 0): 0, (0, 0, 1): 0, (0, 0, 2): 0,
    (0, 1, 0): 0, (0, 1, 1): 1, (0, 1, 2): 0,
    (0, 2, 0): 0, (0, 2, 1): 2, (0, 2, 2): 0,
    (1, 0, 0): 1, (1, 0, 1): 1, (1, 0, 2): 1,
    (1, 1, 0): 1, (1, 1, 1): 1, (1, 1, 2): 2,
    (1, 2, 0): 0, (1, 2, 1): 1, (1, 2, 2): 2,
}

T_MID = {
    (0, 0, 0): 0, (0, 0, 1): 0, (0, 0, 2): 0,
    (0, 1, 0): 0, (0, 1, 1): 1, (0, 1, 2): 0,
    (0, 2, 0): 0, (0, 2, 1): 2, (0, 2, 2): 0,
    (1, 0, 0): 1, (1, 0, 1): 1, (1, 0, 2): 1,
    (1, 1, 0): 1, (1, 1, 1): 1, (1, 1, 2): 2,
    (1, 2, 0): 0, (1, 2, 1): 1, (1, 2, 2): 2,
    (2, 0, 0): 0, (2, 0, 1): 0, (2, 0, 2): 2,
    (2, 1, 0): 1, (2, 1, 1): 0, (2, 1, 2): 2,
    (2, 2, 0): 0, (2, 2, 1): 2, (2, 2, 2): 2,
}

T_HIGH = {
    (0, 0, 0): 0, (0, 0, 1): 0,
    (0, 1, 0): 0, (0, 1, 1): 0,
    (0, 2, 0): 0, (0, 2, 1): 0,
    (1, 0, 0): 1, (1, 0, 1): 1,
    (1, 1, 0): 1, (1, 1, 1): 2,
    (1, 2, 0): 0, (1, 2, 1): 2,
    (2, 0, 0): 0, (2, 0, 1): 2,
    (2, 1, 0): 0, (2, 1, 1): 2,
    (2, 2, 0): 2, (2, 2, 1): 2,
}

T_TOP = {
    (0, 0, 0): 0, (0, 0, 1): 0,
    (0, 1, 0): 0, (0, 1, 1): 0,
    (1, 0, 0): 0, (1, 0, 1): 1,
    (1, 1, 0): 1, (1, 1, 1): 1,
    (2, 0, 0): 1, (2, 0, 1): 1,
    (2, 1, 0): 1, (2, 1, 1): 1,
}

W_BOT = {(a, b): (0 if a == b else 1) for a in range(2) for b in range(3)}
W_MID = {(a, b): (0 if a == b else (2 if (a, b) == (2, 1) else 1)) for a in range(3) for b in range(3)}
W_HI = {(a, b): (0 if (a, b) in ((0, 0), (2, 1)) else 1) for a in range(3) for b in range(2)}
W_TOP = {(a, b): (1 if (a, b) == (0, 0) else 0) for a in range(2) for b in range(2)}


def psi_cup2(cfg: tuple[int, ...]) -> int:
    n = len(cfg)
    total = W_BOT[(cfg[0], cfg[1])] + W_HI[(cfg[n - 2], cfg[n - 1])] + W_TOP[(cfg[n - 1], cfg[0])]
    for i in range(1, n - 2):
        total += W_MID[(cfg[i], cfg[i + 1])]
    return total


def is_dag(edges: list[tuple[tuple[int, ...], tuple[int, ...]]]) -> tuple[bool, int]:
    """Check if directed edge list forms a DAG and return (is_acyclic, max_path_len)."""
    nodes = set()
    adj: dict[tuple[int, ...], list[tuple[int, ...]]] = {}
    indeg: dict[tuple[int, ...], int] = {}
    for u, v in edges:
        nodes.add(u)
        nodes.add(v)
        adj.setdefault(u, []).append(v)
        indeg[v] = indeg.get(v, 0) + 1
        indeg.setdefault(u, 0)
    queue = [u for u in nodes if indeg[u] == 0]
    visited = 0
    depth = {u: 0 for u in nodes}
    while queue:
        u = queue.pop()
        visited += 1
        du = depth[u]
        for v in adj.get(u, []):
            if du + 1 > depth[v]:
                depth[v] = du + 1
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return (visited == len(nodes)), (max(depth.values()) if depth else 0)


def check_1_cup2_all_n_universal() -> str:
    """Theorem 2 (Universal n-independent certificates for CUP-2, ALL n >= 4)."""
    # 1. All 87 table entries satisfy Delta Psi_CUP2 <= 0; exact counts: 45 privileged (15 Delta==0, 30 Delta<0), 42 stay
    total_entries = 0
    priv_cnt = 0
    zero_cnt = 0
    neg_cnt = 0
    for tbl, wL, wR in [
        (T_BOT, W_TOP, W_BOT),
        (T_LOW, W_BOT, W_MID),
        (T_MID, W_MID, W_MID),
        (T_HIGH, W_MID, W_HI),
        (T_TOP, W_HI, W_TOP),
    ]:
        for (L, S, R), ns in tbl.items():
            total_entries += 1
            delta = (wL[(L, ns)] + wR[(ns, R)]) - (wL[(L, S)] + wR[(S, R)])
            assert delta <= 0
            if ns != S:
                priv_cnt += 1
                if delta == 0:
                    zero_cnt += 1
                else:
                    neg_cnt += 1
    assert total_entries == 87 and priv_cnt == 45 and zero_cnt == 15 and neg_cnt == 30

    # 2. Exact 14-state stay-automaton fixed point proves zero deadlocks for ALL n >= 4!
    s0 = {(t, b, x1) for (t, b, x1), v in T_BOT.items() if v == b}
    s1 = {(t, b, x1, x2) for (t, b, x1) in s0 for x2 in range(3) if T_LOW[(b, x1, x2)] == x1}
    reach = set(s1)
    while True:
        nxt = set(reach)
        for t, b, u, v in reach:
            for w in range(3):
                if T_MID[(u, v, w)] == v:
                    nxt.add((t, b, v, w))
        if nxt == reach:
            break
        reach = nxt
    assert len(reach) == 14
    deadlocks = [(t, b, u, v) for (t, b, u, v) in reach if T_HIGH[(u, v, t)] == v and T_TOP[(v, t, b)] == t]
    assert len(deadlocks) == 0

    # 3. Verify NO Delta == 0 move creates an interior (2, 1) edge
    for (L, S, R), ns in T_LOW.items():
        if ns != S and (W_BOT[(L, ns)] + W_MID[(ns, R)]) == (W_BOT[(L, S)] + W_MID[(S, R)]):
            assert (ns, R) != (2, 1)
    for (L, S, R), ns in T_MID.items():
        if ns != S and (W_MID[(L, ns)] + W_MID[(ns, R)]) == (W_MID[(L, S)] + W_MID[(S, R)]):
            assert (L, ns) != (2, 1) and (ns, R) != (2, 1)
    for (L, S, R), ns in T_HIGH.items():
        if ns != S and (W_MID[(L, ns)] + W_HI[(ns, R)]) == (W_MID[(L, S)] + W_HI[(S, R)]):
            assert (L, ns) != (2, 1)

    return (
        "PASS: all 87 CUP-2 entries verified Delta Psi <= 0 (15 Delta==0, 30 Delta<0, 42 stay); "
        "14-state stay-automaton certifies 0 deadlocks for ALL n>=4; 0 creation of (2,1) at Delta==0"
    )


def check_2_cup2_exhaustive_n4_to_n8() -> str:
    """Exhaustive verification of Psi_CUP2 across all 4*3^{n-2} configs for n = 4..8."""
    total_cfgs = 0
    max_chains = []
    for n in range(4, 9):
        tbls = [T_BOT, T_LOW] + [T_MID] * (n - 4) + [T_HIGH, T_TOP]
        ms = [2] + [3] * (n - 2) + [2]
        # Construct exact good cycle G of length 3n - 2 starting from 0^n
        gc = []
        gc_set = set()
        cur = (0,) * n
        movers_seen = set()
        for _ in range(3 * n - 2):
            assert cur not in gc_set
            gc.append(cur)
            gc_set.add(cur)
            privs = []
            for i in range(n):
                ns = tbls[i][(cur[(i - 1) % n], cur[i], cur[(i + 1) % n])]
                if ns != cur[i]:
                    privs.append((i, ns))
            assert len(privs) == 1, f"Good config {cur} must have exactly 1 privilege"
            movers_seen.add(privs[0][0])
            nxt = list(cur)
            nxt[privs[0][0]] = privs[0][1]
            cur = tuple(nxt)
        assert cur == (0,) * n and len(movers_seen) == n

        psi1_set = set()
        zero_edges_ge2 = []
        for cfg in product(*(range(m) for m in ms)):
            total_cfgs += 1
            v0 = psi_cup2(cfg)
            assert v0 >= 1
            if v0 == 1:
                psi1_set.add(cfg)
            has_priv = False
            for i in range(n):
                ns = tbls[i][(cfg[(i - 1) % n], cfg[i], cfg[(i + 1) % n])]
                if ns != cfg[i]:
                    has_priv = True
                    nxt = list(cfg)
                    nxt[i] = ns
                    nxt_t = tuple(nxt)
                    v1 = psi_cup2(nxt_t)
                    assert v1 <= v0
                    if v1 == v0 and v0 >= 2:
                        zero_edges_ge2.append((cfg, nxt_t))
            assert has_priv
        assert psi1_set == gc_set, f"Expected exact equality {{Psi==1}} == G at n={n}"
        acyc, max_ch = is_dag(zero_edges_ge2)
        assert acyc and max_ch == 3 * n - 10
        max_chains.append((n, max_ch))

    return (
        f"PASS: {total_cfgs} CUP-2 configs (n=4..8) exhaustively verified: "
        f"exact {{Psi==1}}==G (0 extras!), Delta<=0, Delta==0 on Psi>=2 acyclic with exact max_ch=3n-10: {max_chains}"
    )


# --- sol3v1 Universal Subset-Move System on (2, 3, ..., 3) ---

W0_SUB = {(0, 0): 0, (0, 1): 1, (0, 2): 1, (1, 0): 2, (1, 1): 0, (1, 2): 1}


def psi_sol3v1(cfg: tuple[int, ...]) -> int:
    total = W0_SUB[(cfg[0], cfg[1])] + (1 if cfg[-1] <= cfg[0] else 0)
    for i in range(1, len(cfg) - 1):
        if cfg[i] != cfg[i + 1]:
            total += 1
    return total


def sol3v1_priv(cfg: tuple[int, ...]) -> list[tuple[int, int]]:
    n = len(cfg)
    priv = []
    if (cfg[0] + 1) % 2 == cfg[1] % 2:
        priv.append((0, 1 - cfg[0]))
    for i in range(1, n - 1):
        if (cfg[i] + 1) % 3 == cfg[i - 1] or (cfg[i] + 1) % 3 == cfg[i + 1]:
            priv.append((i, (cfg[i] + 1) % 3))
    if cfg[n - 2] == cfg[0] and (cfg[0] + 1) % 3 != cfg[n - 1]:
        priv.append((n - 1, (cfg[0] + 1) % 3))
    return priv


def check_3_sol3v1_all_n_universal() -> str:
    """Theorem 1 (Universal n-independent block-boundary & lockstep certificates for sol3v1, ALL n >= 3)."""
    wint = lambda a, b: 0 if a == b else 1
    wtop = lambda c, a: 1 if c <= a else 0
    p0p = lambda x0, x1: (x0 + 1) % 2 == x1 % 2
    p1lp = lambda x0, x1: (x1 + 1) % 3 == x0
    min_edge = lambda a, b: (b + 1) % 3 == a
    ptopp = lambda x0, xm, xt: xm == x0 and (x0 + 1) % 3 != xt

    # 1. Interior block [l, r]
    for a, b, c, d in product(range(3), repeat=4):
        if min_edge(a, b) or min_edge(d, c):
            assert wint(a, (b + 1) % 3) + wint((c + 1) % 3, d) <= wint(a, b) + wint(c, d)
    # 2. Left-anchored interior block [1, r] (P_0 fixed)
    for x0 in range(2):
        for x1, xr, d in product(range(3), repeat=3):
            if p1lp(x0, x1) or min_edge(d, xr):
                assert W0_SUB[(x0, (x1 + 1) % 3)] + wint((xr + 1) % 3, d) <= W0_SUB[(x0, x1)] + wint(xr, d)
    # 3. P_0 alone
    for x0 in range(2):
        for x1, xt in product(range(3), repeat=2):
            if p0p(x0, x1):
                assert W0_SUB[(1 - x0, x1)] + wtop(xt, 1 - x0) <= W0_SUB[(x0, x1)] + wtop(xt, x0)
    # 4. {P_0, P_1..P_r} simultaneous
    for x0 in range(2):
        for x1, xr, d, xt in product(range(3), repeat=4):
            if p0p(x0, x1) and (p1lp(x0, x1) or min_edge(d, xr)):
                lhs = W0_SUB[(1 - x0, (x1 + 1) % 3)] + wint((xr + 1) % 3, d) + wtop(xt, 1 - x0)
                rhs = W0_SUB[(x0, x1)] + wint(xr, d) + wtop(xt, x0)
                assert lhs <= rhs
    # 5. P_{n-1} alone and simultaneous {P_0, P_{n-1}}
    for x0 in range(2):
        for xm, xt in product(range(3), repeat=2):
            if ptopp(x0, xm, xt):
                assert wint(xm, (x0 + 1) % 3) + wtop((x0 + 1) % 3, x0) <= wint(xm, xt) + wtop(xt, x0)
                for x1 in range(3):
                    if p0p(x0, x1):
                        lhs = W0_SUB[(1 - x0, x1)] + wint(xm, (x0 + 1) % 3) + wtop((x0 + 1) % 3, 1 - x0)
                        rhs = W0_SUB[(x0, x1)] + wint(xm, xt) + wtop(xt, x0)
                        assert lhs <= rhs
    # 6. Lockstep rigidity at Delta == 0
    assert all((x0 + 1) % 3 != 0 for x0 in range(2))
    for x1, xt in product(range(3), repeat=2):
        if p0p(0, x1) and W0_SUB[(1, x1)] + wtop(xt, 1) == W0_SUB[(0, x1)] + wtop(xt, 0):
            assert xt == 1
        if p0p(1, x1) and W0_SUB[(0, x1)] + wtop(xt, 0) == W0_SUB[(1, x1)] + wtop(xt, 1):
            assert x1 == 2 and xt != 1

    return (
        "PASS: all 5 sol3v1 block-boundary monotonicity inequalities, simultaneous {P_0, P_{n-1}} "
        "monotonicity, and lockstep Delta==0 rigidity verified universally for ALL n>=3"
    )


def check_4_sol3v1_exhaustive_subset_n3_to_n6() -> str:
    """Exhaustive verification of ALL subset moves of sol3v1 for n = 3..6."""
    total_cfgs = 0
    total_subset_edges = 0
    max_chains = []
    for n in range(3, 7):
        # Good cycle of length 3n - 2 starting from (0, ..., 0, 1)
        start = (0,) * (n - 1) + (1,)
        gc_set = set()
        cur = start
        movers_seen = set()
        for _ in range(3 * n - 2):
            assert cur not in gc_set
            gc_set.add(cur)
            pr = sol3v1_priv(cur)
            assert len(pr) == 1
            movers_seen.add(pr[0][0])
            nxt = list(cur)
            nxt[pr[0][0]] = pr[0][1]
            cur = tuple(nxt)
        assert cur == start and len(movers_seen) == n

        psi1_set = set()
        zero_edges_ge2 = []
        for cfg in product(*([range(2)] + [range(3)] * (n - 1))):
            total_cfgs += 1
            v0 = psi_sol3v1(cfg)
            assert v0 >= 1
            if v0 == 1:
                psi1_set.add(cfg)
            pr = sol3v1_priv(cfg)
            k = len(pr)
            assert k >= 1  # Liveness!
            for mask in range(1, 1 << k):
                total_subset_edges += 1
                nxt = list(cfg)
                for bit in range(k):
                    if (mask >> bit) & 1:
                        nxt[pr[bit][0]] = pr[bit][1]
                nxt_t = tuple(nxt)
                v1 = psi_sol3v1(nxt_t)
                assert v1 <= v0
                if v1 == v0 and v0 >= 2:
                    zero_edges_ge2.append((cfg, nxt_t))
        assert psi1_set == (gc_set | {(0,) * n}), f"Expected {{Psi==1}} == G U {{0^n}} at n={n}"
        acyc, max_ch = is_dag(zero_edges_ge2)
        assert acyc
        max_chains.append((n, max_ch))

    return (
        f"PASS: {total_cfgs} sol3v1 configs & {total_subset_edges} subset moves (n=3..6) exhaustively verified: "
        f"exact {{Psi==1}}==G U {{0^n}}, Delta<=0 on ALL subset moves, Delta==0 on Psi>=2 acyclic: {max_chains}"
    )


def main() -> int:
    this_file = Path(__file__).resolve()
    ast_zero_float_audit(this_file)

    r1 = check_1_cup2_all_n_universal()
    r2 = check_2_cup2_exhaustive_n4_to_n8()
    r3 = check_3_sol3v1_all_n_universal()
    r4 = check_4_sol3v1_exhaustive_subset_n3_to_n6()

    lines = [
        "=== Sweep #24 (Contribution #30): All-n Circular Lyapunov Proofs for Dijkstra Token Rings ===",
        "AST zero-float audit: PASS (0 float literals, 0 float() calls, 0 ast.Div)",
        f"Check 1 (CUP-2 Universal All-n Table & 14-State Liveness Automaton): {r1}",
        f"Check 2 (CUP-2 Exhaustive Full-Graph Verification n=4..8): {r2}",
        f"Check 3 (sol3v1 Universal All-n Subset-Move Block-Boundary & Lockstep): {r3}",
        f"Check 4 (sol3v1 Exhaustive Subset-Move Verification n=3..6): {r4}",
        "OVERALL: ALL PASS",
    ]
    digest = hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()[:16]
    lines.append(f"SHA256-16: {digest}")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
