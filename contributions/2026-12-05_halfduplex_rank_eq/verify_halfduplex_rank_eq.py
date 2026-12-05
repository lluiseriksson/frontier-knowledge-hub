#!/usr/bin/env python3
"""Zero-float exact algebraic & combinatorial verifier for arXiv:2611.36181 (Cycle #484):
Rank Bounds for Half-Duplex Communication and a Linear Separation of Adversaries.
"""

from fractions import Fraction
import hashlib
import itertools
import json
from math import comb
from pathlib import Path


def rref_rank_fraction(mat):
    """Exact rational RREF rank (zero floats)."""
    m = len(mat)
    n = len(mat[0])
    A = [[Fraction(x) for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        A[r] = [v / pv for v in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [A[i][j] - fac * A[r][j] for j in range(n)]
        r += 1
    return r


def det_fraction(mat):
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    d = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            d = -d
        pv = A[col][col]
        d *= pv
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] / pv
                for j in range(col, n):
                    A[r][j] -= fac * A[col][j]
    return d


def verify_rank2_witness_and_compat():
    K = [
        [1, 1, 1, 0],
        [1, 1, 0, 1],
        [1, 0, 1, 1],
        [0, 1, 1, 1],
    ]
    assert det_fraction(K) == Fraction(-3)
    assert rref_rank_fraction(K) == 4

    M = [
        [1, 1, 1, 0],
        [1, -1, 0, 1],
        [2, 0, 1, 1],
        [0, 2, 1, -1],
    ]
    assert rref_rank_fraction(M) == 2
    # Check exact zero-pattern equivalence with K
    for i in range(4):
        for j in range(4):
            assert (M[i][j] == 0) == (K[i][j] == 0)
    # Check tensor factorization M = A B^T
    A = [[1, 0], [0, 1], [1, 1], [1, -1]]
    B = [[1, 1], [1, -1], [1, 0], [0, 1]]
    prod = [[sum(A[i][t] * B[j][t] for t in range(2)) for j in range(4)] for i in range(4)]
    assert prod == M
    # Check rank-1 impossibility on rows 0 & 3, cols 0 & 3:
    assert K[0][0] != 0 and K[3][3] != 0 and K[0][3] == 0 and K[3][0] == 0
    return {"det_K": -3, "rank_K": 4, "rank_M": 2}


def verify_triangular_fooling_sequences():
    # Theorem 5.1: explicit length 2^n + 1 triangular fooling sequences for EQ_n, DISJ_n, GT_n
    counts = {}
    for n in range(1, 8):
        N = 1 << n
        # 1. EQ_n: (0,0),...,(N-1,N-1), (0, 1)
        eq_seq = [(x, x) for x in range(N)] + [(0, 1)]
        assert len(eq_seq) == N + 1
        # 2. DISJ_n: subsets sorted by decreasing popcount (S, ~S), then (1, 1)
        mask = N - 1
        subsets = sorted(range(N), key=lambda s: (-bin(s).count("1"), s))
        disj_seq = [(s, s ^ mask) for s in subsets] + [(1, 1)]
        assert len(disj_seq) == N + 1
        # 3. GT_n: strictly decreasing (x, x), then (1, 0)
        gt_seq = [(x, x) for x in range(N - 1, -1, -1)] + [(1, 0)]
        assert len(gt_seq) == N + 1

        # Verify triangular condition (i < j => not (f(xi,yi) == f(xi,yj) == f(xj,yj)))
        # For large n=7 check n<=6 all pairs cleanly (C(65,2)=2080) and n=7 (C(129,2)=8256) quickly
        pairs_checked = 0
        for name, seq, fn in [
            ("EQ", eq_seq, lambda a, b: int(a == b)),
            ("DISJ", disj_seq, lambda a, b: int((a & b) == 0)),
            ("GT", gt_seq, lambda a, b: int(a > b)),
        ]:
            for i in range(len(seq)):
                xi, yi = seq[i]
                di = fn(xi, yi)
                for j in range(i + 1, len(seq)):
                    xj, yj = seq[j]
                    dj = fn(xj, yj)
                    dc = fn(xi, yj)
                    assert not (di == dc == dj), f"Failed {name} n={n} at ({i},{j})"
                    pairs_checked += 1
        counts[str(n)] = {"seq_len": N + 1, "pairs_per_fn": pairs_checked, "lb_depth": n + 1}
    return counts


def central_trinomial(k):
    """Exact T_k = [x^k](1 + x + x^2)^k = sum_{j=0}^{k//2} C(k, j) * C(k - j, j)."""
    return sum(comb(k, j) * comb(k - j, j) for j in range(k // 2 + 1))


def verify_honest_equality_protocol_and_crossover():
    # Verify exact T_k, pigeonhole (2k+1) * T_k >= 3^k, and find first crossover k_min(n)+2 < n+1
    t_vals = {}
    first_crossover = None
    max_n = 40
    min_depths = {}
    for k in range(1, 35):
        # Also verify full layer distribution {0..2k} matches 3^k
        dist = {}
        if k <= 8:
            for w in itertools.product((0, 1, 2), repeat=k):
                s = sum(w)
                dist[s] = dist.get(s, 0) + 1
            assert dist[k] == central_trinomial(k)
            assert max(dist.values()) == dist[k]
            assert sum(dist.values()) == 3**k
        tk = central_trinomial(k)
        t_vals[str(k)] = tk
        assert (2 * k + 1) * tk >= 3**k

    for n in range(1, max_n + 1):
        target = 1 << n
        k_min = next(k for k in range(1, 35) if central_trinomial(k) >= target)
        hon_depth = k_min + 2
        mal_depth = n + 1
        min_depths[str(n)] = {"k_min": k_min, "honest": hon_depth, "malicious": mal_depth}
        if first_crossover is None and hon_depth < mal_depth:
            first_crossover = {"n": n, "k_min": k_min, "T_k": central_trinomial(k_min), "two_n": target, "honest": hon_depth, "malicious": mal_depth}

    assert first_crossover is not None
    assert first_crossover["n"] == 10
    assert first_crossover["honest"] == 10 and first_crossover["malicious"] == 11

    # Simulate the ACTUAL ternary protocol exhaustively for n=4 (T_4 = 19 >= 16 inputs!) and n=3 (T_3 = 7? No k=4 gives 19>=8, k=2 gives 3<4; k=4 for n=4!)
    # Check n=4, k=4 over all 16x16 input pairs (x,y) and ALL 2^4 = 16 adversary strings c in {0,1}^4!
    words_4 = [w for w in itertools.product((0, 1, 2), repeat=4) if sum(w) == 4][:16]
    assert len(words_4) == 16
    sim_runs = 0
    for x in range(16):
        wx = words_4[x]
        for y in range(16):
            wy = words_4[y]
            for adv in itertools.product((0, 1), repeat=4):
                dA, dB = 0, 0
                for t in range(4):
                    p, q = wx[t], wy[t]
                    c = adv[t]
                    # Alice actions: 0->recv expect 0; 1->send 0; 2->send 1
                    # Bob actions: 0->send 0; 1->send 1; 2->recv expect 1
                    if p == 0:
                        rx_A = 0 if q == 0 else (1 if q == 1 else c)
                        if rx_A != 0:
                            dA = 1
                    if q == 2:
                        rx_B = c if p == 0 else (0 if p == 1 else 1)
                        if rx_B != 1:
                            dB = 1
                ans = int(not (dA or dB))
                assert ans == int(x == y), f"Protocol failed x={x}, y={y}, adv={adv}"
                sim_runs += 1
    assert sim_runs == 16 * 16 * 16
    return {
        "T_1_to_10": {str(k): t_vals[str(k)] for k in range(1, 11)},
        "first_strict_crossover": first_crossover,
        "exhaustive_n4_k4_runs": sim_runs,
    }


def verify_or_hierarchy_and_ip_f2():
    # Exhaustively verify NO 1-round honest protocol computes OR(x,y) for x,y in {0,1}
    # Actions: 's0', 's1', 'r'
    actions = ["s0", "s1", "r"]
    for a0, a1, b0, b1 in itertools.product(actions, repeat=4):
        alice = {0: a0, 1: a1}
        bob = {0: b0, 1: b1}
        # Collect both Alice's and Bob's possible views (local_input, received_bit_or_send) for each (x,y)
        views_A = {(0, 0): set(), (0, 1): set(), (1, 0): set(), (1, 1): set()}
        views_B = {(0, 0): set(), (0, 1): set(), (1, 0): set(), (1, 1): set()}
        for x in (0, 1):
            for y in (0, 1):
                ax, by = alice[x], bob[y]
                if ax != "r":
                    views_A[(x, y)].add((x, "send"))
                else:
                    if by == "s0":
                        views_A[(x, y)].add((x, 0))
                    elif by == "s1":
                        views_A[(x, y)].add((x, 1))
                    else:
                        views_A[(x, y)].add((x, 0))
                        views_A[(x, y)].add((x, 1))
                if by != "r":
                    views_B[(x, y)].add((y, "send"))
                else:
                    if ax == "s0":
                        views_B[(x, y)].add((y, 0))
                    elif ax == "s1":
                        views_B[(x, y)].add((y, 1))
                    else:
                        views_B[(x, y)].add((y, 0))
                        views_B[(x, y)].add((y, 1))
        # Both parties must output OR(x,y): Alice must separate (0,0) vs (0,1) AND Bob must separate (0,0) vs (1,0)
        assert (views_A[(0, 0)] & views_A[(0, 1)]) or (views_B[(0, 0)] & views_B[(1, 0)]), (
            f"Unexpected 1-round OR protocol {(a0, a1, b0, b1)}"
        )

    # Verify F_2 rank of IP_n diagonal constant matrix A_{ij} = (x_i . y_j + 1 + c) mod 2 is <= n + 1
    def f2_rank(mat):
        m = len(mat)
        n = len(mat[0])
        A = [list(row) for row in mat]
        r = 0
        for col in range(n):
            piv = next((i for i in range(r, m) if A[i][col] == 1), None)
            if piv is None:
                continue
            A[r], A[piv] = A[piv], A[r]
            for i in range(m):
                if i != r and A[i][col] == 1:
                    A[i] = [A[i][j] ^ A[r][j] for j in range(n)]
            r += 1
        return r

    ip_ranks = {}
    for n in range(1, 6):
        vecs = list(itertools.product((0, 1), repeat=n))
        for c in (0, 1):
            M = [[(sum(x[t] * y[t] for t in range(n)) + 1 + c) % 2 for y in vecs] for x in vecs]
            rk = f2_rank(M)
            assert rk <= (n if c == 1 else n + 1)
        ip_ranks[str(n)] = {"max_f2_rank_c0": n + 1, "max_f2_rank_c1": n}
    return {"or_81_protocols_ruled_out": 81, "ip_f2_ranks": ip_ranks}


def main():
    rk = verify_rank2_witness_and_compat()
    fl = verify_triangular_fooling_sequences()
    hon = verify_honest_equality_protocol_and_crossover()
    or_ip = verify_or_hierarchy_and_ip_f2()

    cert = {
        "cycle": 484,
        "arxiv_id": "2611.36181",
        "title": "Rank Bounds for Half-Duplex Communication and a Linear Separation of Adversaries",
        "witness": rk,
        "fooling_sequences": fl,
        "honest_equality": hon,
        "or_and_ip": or_ip,
        "status": "ALL PASS",
    }
    raw = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).resolve().parent / "cert_halfduplex_rank_eq.json"
    cert_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()

    print("CYCLE_484_PAPER: arXiv:2611.36181")
    print(f"Witness: det(K)={rk['det_K']}, rank(K)={rk['rank_K']}, rank(M)={rk['rank_M']}")
    print(f"Fooling: n=1..7 exact bounds, crossover={hon['first_strict_crossover']}, sim_runs={hon['exhaustive_n4_k4_runs']}")
    print(f"OR/IP: 81_protocols_impossible={or_ip['or_81_protocols_ruled_out']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
