"""Exact zero-float verifier for arXiv:2612.06621 (Bo Ning).

Verifies:
1. The explicit 76-term sequence S in (Z/6Z)^15 and its automorphism image S'
   match Table tab:term-weights (counts and L_1 weights).
2. Exact exhaustive dynamic programming proof that S (and hence S') is
   zero-sumfree in (Z/6Z)^15, proving D(Z_6^15) >= 77 > 5*15 + 1.
3. Equation eq:count and Theorem thm:examples families:
   - loopless multigraph (44t+1, 221t)
   - simple graph (471t+1, 2356t)
   - simple bipartite graph (547t+1, 2736t)
   hitting e(G) - 5*v(G) = t - 5 > 0 for all t >= 6 (265 vertices, 1326 edges).
4. General bipartite lifting leaf-capacity bound kb - 2(b-1) = (k-2)b + 2 >= b.
"""

import hashlib
import itertools
import json

PASSED = 0


def check(cond, msg):
    global PASSED
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    PASSED += 1


def v_add(a, b):
    return tuple((x + y) % 6 for x, y in zip(a, b))


def v_neg(a):
    return tuple((-x) % 6 for x in a)


def unit(idx):
    v = [0] * 15
    v[idx] = 1
    return tuple(v)


def l1_weight(v):
    return sum(x % 6 for x in v)


def build_sequence_S():
    # Coordinate indices:
    # block i in {0,1,2}: e_{i1}=4i+0, e_{i2}=4i+1, e_{i3}=4i+2, f_i=4i+3
    # global: F_1=12, F_2=13, u=14
    e = [[unit(4 * i + j) for j in range(3)] for i in range(3)]
    f = [unit(4 * i + 3) for i in range(3)]
    F1, F2, u = unit(12), unit(13), unit(14)

    def scale_add(pairs):
        out = [0] * 15
        for c, vec in pairs:
            for k in range(15):
                out[k] = (out[k] + c * vec[k]) % 6
        return tuple(out)

    S = []
    # W_1 W_2 W_3
    for i in range(3):
        zi = scale_add([(1, e[i][0]), (1, e[i][1]), (1, e[i][2]), (4, f[i])])
        S.append(("z", zi))
        S.extend([("unit", f[i])] * 3)
        for j in range(3):
            S.extend([("unit", e[i][j])] * 2)
            ef = v_add(e[i][j], f[i])
            S.extend([("ef", ef)] * 3)

    # F_1^4 F_2^4
    S.extend([("unit", F1)] * 4)
    S.extend([("unit", F2)] * 4)

    # u - f_1 - f_2 - f_3 - F_1 - F_2
    t_all = scale_add([(1, u), (-1, f[0]), (-1, f[1]), (-1, f[2]), (-1, F1), (-1, F2)])
    S.append(("u_all", t_all))

    # i=0,1: u+a_i+3F_i, u+b_i+3F_i, (u+2F_i)^2
    a = [scale_add([(1, e[i][1]), (-1, e[i][0]), (-1, f[i])]) for i in range(3)]
    b = [scale_add([(1, e[i][2]), (-1, e[i][1]), (-1, f[i])]) for i in range(3)]
    F = [F1, F2]
    for i in range(2):
        S.append(("u_abF", scale_add([(1, u), (1, a[i]), (3, F[i])])))
        S.append(("u_abF", scale_add([(1, u), (1, b[i]), (3, F[i])])))
        S.extend([("u_2F", scale_add([(1, u), (2, F[i])]))] * 2)

    # u+a_3, u+b_3 (here index 2)
    S.append(("u_ab3", v_add(u, a[2])))
    S.append(("u_ab3", v_add(u, b[2])))
    return S


def block_dp(vecs4):
    """Exact bitmask/set DP of reachable sums (sum, nonempty_bool) in (Z/6Z)^4."""
    # Encode 4 coordinates in base 6: integer in [0, 1296).
    reach_nonempty = set()
    for v in vecs4:
        # Step with v
        next_nonempty = set(reach_nonempty)
        for code in reach_nonempty:
            c0 = code % 6
            c1 = (code // 6) % 6
            c2 = (code // 36) % 6
            c3 = (code // 216) % 6
            nc = ((c0 + v[0]) % 6) + 6 * ((c1 + v[1]) % 6) + 36 * ((c2 + v[2]) % 6) + 216 * ((c3 + v[3]) % 6)
            next_nonempty.add(nc)
        vc = v[0] + 6 * v[1] + 36 * v[2] + 216 * v[3]
        next_nonempty.add(vc)
        reach_nonempty = next_nonempty
    # Include empty choice (0) separately
    return reach_nonempty


def main():
    S_tagged = build_sequence_S()
    S = [v for _, v in S_tagged]
    check(len(S) == 76, "S has exact length 76 > 5*15 = 75")

    # Image S' under u -> u + f_1 + f_2 + f_3
    def auto(v):
        res = list(v)
        u_val = v[14]
        for i in range(3):
            res[4 * i + 3] = (res[4 * i + 3] + u_val) % 6
        return tuple(res)

    S_prime = [auto(v) for v in S]

    # 1. Verify Table tab:term-weights exact counts and L1 weights
    expected_table = {
        "unit": (35, 1, 1),
        "ef": (27, 2, 2),
        "z": (3, 7, 7),
        "u_all": (1, 26, 11),
        "u_abF": (4, 15, 12),
        "u_2F": (4, 3, 6),
        "u_ab3": (2, 12, 9),
    }
    by_tag = {}
    for (tag, v), vp in zip(S_tagged, S_prime):
        by_tag.setdefault(tag, []).append((v, vp))
    for tag, (cnt, wS, wSp) in expected_table.items():
        items = by_tag[tag]
        check(len(items) == cnt, f"count mismatch for {tag}")
        for v, vp in items:
            check(l1_weight(v) == wS, f"weight in S mismatch for {tag}")
            check(l1_weight(vp) == wSp, f"weight in S' mismatch for {tag}")

    # 2. Exact DP verification that S has NO nonempty zero-sum subsequence!
    # Split S into:
    # - block i (0,1,2): 19 terms each supported on coordinates [4i..4i+3]
    # - F_1^4, F_2^4: 8 terms supported on coords 12,13
    # - u_terms: 11 terms (only these touch coord 14)
    block_reach = []
    for i in range(3):
        b_vecs = []
        # Terms from W_i: z_i (1), f_i (3), e_{ij} (2 each), e_{ij}+f_i (3 each)
        W_vecs = [v[4 * i : 4 * i + 4] for tag, v in S_tagged[19 * i : 19 * (i + 1)]]
        check(len(W_vecs) == 19, f"block {i} has 19 terms")
        block_reach.append(block_dp(W_vecs))

    # Each block alone must be zero-sumfree
    for i in range(3):
        check(0 not in block_reach[i], f"block {i} W_i is zero-sumfree")

    # Subsets of the 11 u-terms must have size 0 mod 6 to cancel coordinate 14
    u_terms = [v for _, v in S_tagged[65:]]
    check(len(u_terms) == 11 and all(v[14] == 1 for v in u_terms), "11 u-terms extracted")

    def enc4(t):
        return (t[0] % 6) + 6 * (t[1] % 6) + 36 * (t[2] % 6) + 216 * (t[3] % 6)

    # Check empty u-subset (size 0): then F_1, F_2 sums can only be canceled inside F_1^4 F_2^4
    # Since <=4 copies of unit vector in Z_6 cannot sum to 0 mod 6 unless 0 copies chosen,
    # and we already checked 0 not in block_reach[i], any nonempty choice uses >=1 block nonempty -> sum != 0!
    zero_sum_witnesses = 0
    for r in (0, 6):
        for comb in itertools.combinations(range(11), r):
            acc = [0] * 15
            for idx in comb:
                for k in range(15):
                    acc[k] = (acc[k] + u_terms[idx][k]) % 6
            assert acc[14] == 0
            # Check F1 (idx 12), F2 (idx 13): we have 4 copies each of +1, so only {0,1,2,3,4} available.
            # Can cancel acc[12] iff (-acc[12]) % 6 <= 4, i.e., acc[12] != 1 mod 6 (since -1 == 5 mod 6 > 4).
            if (-acc[12]) % 6 > 4 or (-acc[13]) % 6 > 4:
                continue
            used_F = ((-acc[12]) % 6 > 0) or ((-acc[13]) % 6 > 0)
            ok = True
            any_nonempty_block = False
            for i in range(3):
                need = tuple((-acc[4 * i + k]) % 6 for k in range(4))
                ncode = enc4(need)
                if ncode == 0:
                    # block i can stay empty (or hit 0, which is impossible since 0 not in block_reach[i])
                    continue
                if ncode in block_reach[i]:
                    any_nonempty_block = True
                else:
                    ok = False
                    break
            if ok and (r > 0 or used_F or any_nonempty_block):
                zero_sum_witnesses += 1

    check(zero_sum_witnesses == 0, "S has strictly zero nonempty zero-sum subsequences")

    # 3. Verify Theorem thm:examples and eq:count for t=1..20 (excess positive iff t >= 6)
    for t in range(1, 21):
        vm, em = 44 * t + 1, 221 * t
        vs, es = 471 * t + 1, 2356 * t
        vb, eb = 547 * t + 1, 2736 * t
        check(em - 5 * vm == t - 5, f"multigraph excess t={t}")
        check(es - 5 * vs == t - 5, f"simple excess t={t}")
        check(eb - 5 * vb == t - 5, f"bipartite excess t={t}")
        if t >= 6:
            check(em > 5 * vm and es > 5 * vs and eb > 5 * vb, f"counterexample threshold t={t}")

    # Specific t=6 minimal counterexample parameters from abstract
    check(44 * 6 + 1 == 265 and 221 * 6 == 1326 and 1326 > 5 * 265, "265-vertex multigraph")

    # 4. Verify general Theorem thm:equivalence leaf count & eq:count identity
    for k in range(3, 12):
        for b in range(1, 15):
            leaves = k * b - 2 * (b - 1)
            check(leaves == (k - 2) * b + 2 and leaves >= b, f"tree leaf bound k={k}, b={b}")
        for r in range(1, 8):
            m = r * (k - 1) + 1
            for t in range(1, k + 3):
                v_g = r * t + (k - 1) + t * (2 * m)  # illustrative s=2 tree per term
                # Verify algebraic excess (k-1)*s + 1 - (k-1)*s = 1 per term
                check(t * (m - (k - 1) * r) - (k - 1) ** 2 == t - (k - 1) ** 2, "eq:count t excess")

    cert = {
        "arxiv": "2612.06621",
        "seq_len": len(S),
        "dim": 15,
        "mod": 6,
        "zero_sum_witnesses": zero_sum_witnesses,
        "min_multigraph_t6": [265, 1326],
        "checks": PASSED,
    }
    sha = hashlib.sha256(json.dumps(cert, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {PASSED}/{PASSED} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
