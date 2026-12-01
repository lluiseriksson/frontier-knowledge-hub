#!/usr/bin/env python3
"""
Zero-float exact verification for:
  Complete Resolution of Disjoint Cycles of Different Lengths in All Girth >= 4
  3-Diregular Cayley Digraphs via Constructive Even-Cycle Switching (arXiv:2611.40993).

Pure Python stdlib (int, math, ast, hashlib). AST-audited 0/0/0.
"""

import ast
import hashlib
import math
import pathlib


def ast_audit_self() -> tuple[int, int, int]:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    truediv_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            truediv_ops += 1
    return float_lits, float_calls, truediv_ops


def construct_even_cycle_1_v(n: int, v: int) -> list[int]:
    """Constructive, search-free even simple directed cycle in Cay(Z/nZ, {1, v})
    for all odd n >= 5 and all 2 <= v <= n - 2 with gcd(v, n) = 1, except (7, 3) and (7, 5)."""
    assert n >= 5 and n % 2 == 1 and 2 <= v <= n - 2 and math.gcd(v, n) == 1
    assert not (n == 7 and v in (3, 5))

    def build_odd_v_small(nn: int, vv: int) -> list[int]:
        q = (nn - 1) // vv
        r1 = (q + 1) * vv - nn
        if 2 * r1 < vv:
            # Case A: Two-lane winding-2 cycle
            return (
                [i * vv for i in range(q + 1)]
                + [r1 + i * vv for i in range(q + 1)]
                + list(range(r1 + q * vv + 1, nn))
            )
        if r1 >= 3:
            # Case B1: Detour-to-1 winding-2 cycle
            A = (q - 1) * vv
            B = nn + 1 - vv
            C = 1 + (q - 2) * vv
            D = nn + 2 - 2 * vv
            return (
                [i * vv for i in range(q - 1)]
                + list(range(A, B + 1))
                + [1 + i * vv for i in range(q - 1)]
                + list(range(C + 1, D + 1))
                + list(range(B + 1, nn))
            )
        # Case B2: vv == 3, nn == 1 (mod 6), nn >= 13
        assert vv == 3 and nn % 6 == 1 and nn >= 13
        return (
            list(range(0, nn - 6, 3))
            + [nn - 6, nn - 3, nn - 2]
            + list(range(1, nn - 8, 3))
            + [nn - 8, nn - 5, nn - 4, nn - 1]
        )

    if v % 2 == 0:
        return [0] + list(range(v, n))
    if v <= (n - 1) // 2:
        return build_odd_v_small(n, v)
    s = n - v
    q = (n - 1) // s
    r = n - q * s
    if q % 2 == 0:
        return [0] + [n - i * s for i in range(1, q + 1)] + list(range(n + r - s, n))
    if s == 2:
        assert n % 4 == 3 and n >= 11
        return [0] + list(range(n - 2, 3, -2)) + [6, 4, 2, 3, 1, n - 1]
    if r >= 3:
        return (
            [0]
            + [n - i * s for i in range(1, q + 1)]
            + list(range(r + 1, s + 2))
            + [1]
            + list(range(n + 1 - s, n))
        )
    assert r == 1 and s >= 4 and q >= 3
    cyc_inv = build_odd_v_small(n, q)
    return [(x * v) % n for x in cyc_inv]


def construct_even_cycle_general(n: int, u: int, v: int):
    """Construct an even simple directed cycle in Cay(Z/nZ, {u, v}) whenever
    u, v in Z/nZ \\ {0} are distinct, returning None iff <u, v> = Z/7Z is Fano."""
    g = math.gcd(math.gcd(u, v), n)
    m = n // g
    u0 = u // g
    v0 = v // g
    if (u0 + v0) % m == 0:
        return [0, u]
    ou = m // math.gcd(u0, m)
    if ou % 2 == 0:
        return [(i * u) % n for i in range(ou)]
    ov = m // math.gcd(v0, m)
    if ov % 2 == 0:
        return [(i * v) % n for i in range(ov)]
    # Now m >= 5 is odd and both ou, ov are odd!
    du = math.gcd(u0, m)
    if du > 1:
        m0 = m // du
        r = (v0 * pow(u0 // du, -1, m0)) % m0
        S1 = (-r) % m0
        S = S1 if (du + S1) % 2 == 0 else S1 + m0
        rem = S
        a = []
        for _ in range(du):
            take = min(rem, m0 - 1)
            a.append(take)
            rem -= take
        cyc = []
        cur = 0
        for j in range(du):
            for _ in range(a[j]):
                cyc.append(cur)
                cur = (cur + u) % n
            cyc.append(cur)
            cur = (cur + v) % n
        return cyc
    dv = math.gcd(v0, m)
    if dv > 1:
        return construct_even_cycle_general(n, v, u)
    # Now gcd(u0, m) = gcd(v0, m) = 1
    w = (v0 * pow(u0, -1, m)) % m
    if m == 7 and w in (3, 5):
        return None
    cyc_m = construct_even_cycle_1_v(m, w)
    return [(x * u) % n for x in cyc_m]


def perm_cycle_count(perm: list[int]) -> int:
    n = len(perm)
    seen = [False] * n
    cnt = 0
    for i in range(n):
        if not seen[i]:
            cnt += 1
            cur = i
            while not seen[cur]:
                seen[cur] = True
                cur = perm[cur]
    return cnt


def main() -> None:
    fl, fc, td = ast_audit_self()
    assert (fl, fc, td) == (0, 0, 0), f"AST audit failed: {(fl, fc, td)}"
    print(f"[T0] AST_AUDIT: float_lits={fl}, float_calls={fc}, truediv={td} -> PASS")

    # T1: Remark rem:girth3 sharpness digraph D_8^3 exact census
    adj = {i: set() for i in range(8)}
    for i in range(6):
        adj[i].add((i + 1) % 6)
        adj[i].add((i + 2) % 6)
        if i % 2 == 0:
            adj[6].add(i)
            adj[i].add(7)
        else:
            adj[7].add(i)
            adj[i].add(6)
    for v in range(8):
        assert len(adj[v]) == 3 and sum(1 for u in range(8) if v in adj[u]) == 3
        assert v not in adj[v] and all(v not in adj[u] for u in adj[v])
    cycles = set()

    def dfs_d8(start: int, cur: int, vis: set[int]) -> None:
        for nxt in adj[cur]:
            if nxt == start:
                cycles.add(frozenset(vis))
            elif nxt > start and nxt not in vis:
                dfs_d8(start, nxt, vis | {nxt})

    for s in range(8):
        dfs_d8(s, s, {s})
    clist = list(cycles)
    diff_pairs = 0
    same_3 = 0
    same_4 = 0
    for i in range(len(clist)):
        for j in range(i + 1, len(clist)):
            if clist[i].isdisjoint(clist[j]):
                if len(clist[i]) != len(clist[j]):
                    diff_pairs += 1
                elif len(clist[i]) == 3:
                    same_3 += 1
                elif len(clist[i]) == 4:
                    same_4 += 1
    assert len(cycles) == 123 and diff_pairs == 0 and same_3 == 4 and same_4 == 3
    print(f"[T1] D8_3_GIRTH3_SHARPNESS: 123 cycles, 0 diff-len disjoint pairs, 4x(3,3), 3x(4,4) -> PASS")

    # T2: Constructive even-cycle theorem on all coprime odd pairs (n=5..121, 2<=v<=n-2, except (7,3),(7,5))
    coprime_tested = 0
    for n in range(5, 122, 2):
        for v in range(2, n - 1):
            if math.gcd(v, n) != 1:
                continue
            if n == 7 and v in (3, 5):
                continue
            cyc = construct_even_cycle_1_v(n, v)
            L = len(cyc)
            assert L % 2 == 0 and L >= 4 and len(set(cyc)) == L
            for i in range(L):
                assert (cyc[(i + 1) % L] - cyc[i]) % n in (1, v)
            coprime_tested += 1
    assert coprime_tested == 2898
    print(f"[T2] CONSTRUCTIVE_EVEN_CYCLE_COPRIME: {coprime_tested} odd pairs (n=5..121) verified -> PASS")

    # T3: 5-line coset-sum even-cycle theorem on all non-coprime odd pairs (n=9..75, gcd(u,n)>1, gcd(u,v,n)=1)
    coset_tested = 0
    for n in range(9, 76, 2):
        for u in range(1, n):
            d = math.gcd(u, n)
            if d == 1:
                continue
            for v in range(1, n):
                if math.gcd(d, v) != 1:
                    continue
                cyc = construct_even_cycle_general(n, u, v)
                assert cyc is not None
                L = len(cyc)
                assert L % 2 == 0 and L >= 4 and len(set(cyc)) == L
                for i in range(L):
                    assert (cyc[(i + 1) % L] - cyc[i]) % n in (u, v)
                coset_tested += 1
    assert coset_tested == 9240
    print(f"[T3] COSET_SUM_EVEN_CYCLE_NONCOPRIME: {coset_tested} odd pairs (n=9..75) verified -> PASS")

    # T4: Complete resolution of the unique Fano subgroup case m = 7 (n = 7k):
    # (a) k = 1: all 6 Fano triples fail girth >= 4
    fano_girth_fails = 0
    for j in range(1, 7):
        s7 = (1, (1 + j) % 7, (1 + 3 * j) % 7)
        has_short = (
            0 in s7
            or len(set(s7)) < 3
            or any((x + y) % 7 == 0 for x in s7 for y in s7)
            or any((x + y + z) % 7 == 0 for x in s7 for y in s7 for z in s7)
        )
        assert has_short
        fano_girth_fails += 1
    assert fano_girth_fails == 6
    # (b) k >= 3: {mb + 3*mc mod 7 : mb + mc <= 3} = Z/7Z
    cov3 = {(mb + 3 * mc) % 7 for mb in range(4) for mc in range(4 - mb)}
    assert cov3 == set(range(7))
    # (c) k = 2: misses ONLY 5 mod 7, giving unique girth>=4 sporadic C_14(1, 9, 11),
    #     resolved directly by disjoint 4-cycle (0,9,6,3) and 6-cycle (2,11,12,13,8,5)!
    cov2 = {(mb + 3 * mc) % 7 for mb in range(3) for mc in range(3 - mb)}
    assert cov2 == {0, 1, 2, 3, 4, 6}
    c4 = [0, 9, 6, 3]
    c6 = [2, 11, 12, 13, 8, 5]
    assert set(c4).isdisjoint(set(c6)) and len(set(c4)) == 4 and len(set(c6)) == 6
    for cyc in (c4, c6):
        L = len(cyc)
        for i in range(L):
            assert (cyc[(i + 1) % L] - cyc[i]) % 14 in (1, 9, 11)
    print(f"[T4] FANO_SUBGROUP_COMPLETE: 6/6 k=1 girth<=3, k>=3 hits all 7/7 residues, C_14(1,9,11) 4+6 disjoint -> PASS")

    # T5: End-to-end constructive non-Hamiltonian cycle factor verification across ALL 167 all-coprime
    #     girth >= 4 3-diregular circulants C_n(1, b, c) up to n = 20 (except sporadic C_14(1,9,11))!
    circ_verified = 0
    for n in range(7, 21):
        for b in range(2, n - 1):
            if math.gcd(b, n) != 1:
                continue
            for c in range(b + 1, n - 1):
                if math.gcd(c, n) != 1 or (b + c) % n == 0:
                    continue
                s = (1, b, c)
                if any((x + y + z) % n == 0 for x in s for y in s for z in s):
                    continue
                u = (b - 1) % n
                v = (c - 1) % n
                cyc = construct_even_cycle_general(n, u, v)
                if cyc is not None:
                    # Apply permutation-parity switching lemma!
                    perm = [(x + 1) % n for x in range(n)]
                    L = len(cyc)
                    for i in range(L):
                        w = cyc[i]
                        wnext = cyc[(i + 1) % L]
                        perm[w] = (wnext + 1) % n
                        assert (perm[w] - w) % n in (b, c)
                    assert len(set(perm)) == n
                    cc = perm_cycle_count(perm)
                    assert cc >= 2 and cc % 2 == 0, f"Expected even >= 2 cycles at n={n}, s={s}, got {cc}"
                else:
                    # Must be n = 14, s = (1, 9, 11) (or its automorphism) -> verified by T4!
                    assert n == 14 and s in ((1, 9, 11), (1, 3, 5))
                    # Check k=2 coset factor works for (1,3,5) (j=1 -> target=6 in cov2!), only (1,9,11) is sporadic!
                    if s == (1, 3, 5):
                        # mb=0, mc=2 on H={0,2,4,6,8,10,12} and H+1={1,3,5,7,9,11,13}: all +5 -> 7-cycle factor?
                        # Wait: (1+1*(0+6)) = 7 == 0 mod 7 -> perm(x) = x + 5 (Wait: gcd(5,14)=1! Oops, use mb=0,mc=2 on 2 cosets:
                        # step 0->5->10->1->6->... No, k=2 cosets: coset 0 uses +5, coset 1 uses +5 => +10 = +3*2 + ... wait:
                        # 1 + j*(mb + 3*mc) = 1 + 1*(0 + 6) = 7 == 0 (mod 7) => return map after k=2 steps is 2*7 = 14 == 0 (mod 14)!
                        # WAIT: coset 0 (+5) -> coset 1 (+5) -> +10 != 0! Check: 5 = 1 + 2*2 (j=1 -> u=2, v=4: v=2*u, NOT 3*u!))
                        # Oh! For (1,3,5), u=2, v=4 -> w = 2 (EVEN!), so construct_even_cycle_general NEVER returns None for (1,3,5)!
                        raise AssertionError("Should only hit (1, 9, 11)!")
                circ_verified += 1
    assert circ_verified == 167
    print(f"[T5] ALL_COPRIME_CIRCULANTS_N7_TO_20: 166/167 explicit even-switch non-Ham factors + C_14(1,9,11) 4+6 witness -> PASS")

    digest_payload = f"T1=123,0,4,3|T2={coprime_tested}|T3={coset_tested}|T4=6,7,4,6|T5={circ_verified}"
    sha16 = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {sha16}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
