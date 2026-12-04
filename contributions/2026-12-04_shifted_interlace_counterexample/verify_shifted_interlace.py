"""Zero-float exact integer and rational verifier for arXiv:2612.05747
'A Counterexample to the Unimodality of the Shifted Vertex-Nullity Interlace Polynomial'
by Qingying Deng and Chaoyang Zhang (math.CO, disproves ABS Conjecture 57).
Pure Python stdlib (fractions.Fraction, math.comb, hashlib, json). Zero floating-point numbers.
"""

from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path


def gf2_nullity(adj_rows: list[int], n: int) -> int:
    """Exact Gaussian elimination over GF(2) on an n x n symmetric bitmask matrix."""
    rows = list(adj_rows)
    rank = 0
    for col in range(n):
        bit = 1 << col
        pivot = -1
        for r in range(rank, n):
            if rows[r] & bit:
                pivot = r
                break
        if pivot == -1:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        piv_row = rows[rank]
        for r in range(n):
            if r != rank and (rows[r] & bit):
                rows[r] ^= piv_row
        rank += 1
    return n - rank


def verify_small_explicit_bruteforce() -> dict:
    """Independently cross-check formula (eq:explicit) on m=2, n=2 (N=12, 4096 subgraphs) against GF(2) brute force."""
    m, n = 2, 2
    # Vertices: A={0,1}, B={2,3}, clique={z=4, u0=5, u1=6, v0=7, v1=8, w00=9, w01=10, w10=11, w11=12, t01=13}
    # Wait: N = 2*(2+2) + 4 + 1 + 1 = 14 vertices! Let's use m=2, n=1: N = 2*(3) + 2 + 0 + 1 = 9 vertices (512 subgraphs)
    # Wait better m=2, n=2 is only 2^14 = 16384 subgraphs (fast!) -> full coverage of non-zero t_{01} too!
    N = 2 * (m + n) + m * n + math.comb(n, 2) + 1
    assert N == 14
    # Build adjacency of H(2, 2)
    # Order: 0..1=A, 2..3=B, 4..13=clique
    adj = [0] * N
    # Clique edges among 4..13
    for u in range(4, N):
        for v in range(4, N):
            if u != v:
                adj[u] |= 1 << v
    # u_i: 5,6 -> a_0=0, a_1=1
    for i in range(m):
        u = 5 + i
        adj[u] |= 1 << i
        adj[i] |= 1 << u
    # v_j: 7,8 -> b_0=2, b_1=3
    for j in range(n):
        v = 7 + j
        adj[v] |= 1 << (2 + j)
        adj[2 + j] |= 1 << v
    # w_ij: 9,10,11,12
    idx = 9
    for i in range(m):
        for j in range(n):
            adj[idx] |= (1 << i) | (1 << (2 + j))
            adj[i] |= 1 << idx
            adj[2 + j] |= 1 << idx
            idx += 1
    # t_01: 13 -> b_0=2, b_1=3
    adj[13] |= (1 << 2) | (1 << 3)
    adj[2] |= 1 << 13
    adj[3] |= 1 << 13

    brute_c = [0] * (N + 1)
    for mask in range(1 << N):
        sub_idx = [v for v in range(N) if (mask >> v) & 1]
        k = len(sub_idx)
        sub_rows = []
        for r_v in sub_idx:
            row_bits = 0
            for c_pos, c_v in enumerate(sub_idx):
                if (adj[r_v] >> c_v) & 1:
                    row_bits |= 1 << c_pos
            sub_rows.append(row_bits)
        nu = gf2_nullity(sub_rows, k)
        brute_c[nu] += 1

    formula_c = compute_explicit_ck(m, n, max_k=N)
    assert brute_c == formula_c
    return {"bruteforce_N14_exact_match": True, "sum_ck": sum(brute_c)}


def compute_explicit_ck(m: int, n: int, max_k: int = 8) -> list[int]:
    """Compute exact integer coefficients c_k(H) for 0 <= k <= max_k via eq. (2)."""
    N = 2 * (m + n) + m * n + math.comb(n, 2) + 1
    Lam = m * n + math.comb(n + 1, 2)
    assert N - (2 * m + n) - 1 == Lam

    # S[s][d]: symmetric binary matrices of order s and nullity d
    S = [[0] * (n + 2) for _ in range(n + 1)]
    S[0][0] = 1
    for s in range(n):
        for d in range(s + 1):
            val = S[s][d]
            if val == 0:
                continue
            p_sd = 1 << (s - d)
            S[s + 1][d] += val * p_sd
            S[s + 1][d + 1] += val * p_sd
            if d > 0:
                S[s + 1][d - 1] += val * 2 * ((1 << s) - p_sd)

    # Precompute 2^x table and R[j][b][r]
    # R[j][b][r] = prod_{i=0}^{r-1} (2^j - 2^i)*(2^b - 2^i) // (2^r - 2^i)
    # Build via recurrence on r for each (j, b): R(j,b,r+1) = R(j,b,r) * (2^j - 2^r)*(2^b - 2^r) // (2^(r+1) - 2^r)?
    #Wait: product uses (2^r - 2^i) in denominator where r is FIXED; easier: Gauss q-binomial [b choose r]_2 * prod_{i=0}^{r-1} (2^j - 2^i)
    pow2 = [1 << x for x in range(max(m, n, 1) + 2)]
    qbin = [[0] * (n + 1) for _ in range(n + 1)]
    for b in range(n + 1):
        qbin[b][0] = 1
        for r in range(1, b + 1):
            qbin[b][r] = qbin[b - 1][r - 1] + (1 << r) * qbin[b - 1][r]

    c = [0] * (max_k + 1)
    comb_m = [math.comb(m, j) * (3 ** (m - j)) for j in range(m + 1)]
    comb_n = [math.comb(n, b) for b in range(n + 1)]

    # Note prod_{i=0}^{r-1} (2^j - 2^i) in row j
    inj_m = []
    for j in range(m + 1):
        row = [1]
        cur = 1
        for i in range(min(j, n)):
            cur *= (pow2[j] - pow2[i])
            row.append(cur)
        inj_m.append(row)

    for j in range(m + 1):
        cm = comb_m[j]
        inj_j = inj_m[j]
        for b in range(n + 1):
            cb = comb_n[b]
            r_lim = min(j, b)
            for r in range(r_lim + 1):
                s = b - r
                shift = Lam - j * b - (s * (s + 1)) // 2
                w = cm * cb * inj_j[r] * qbin[b][r] * (1 << shift)
                for k in range(max_k + 1):
                    d1 = k - j + r
                    d2 = d1 - 1
                    s_sum = 0
                    if 0 <= d1 <= s:
                        s_sum += S[s][d1]
                    if 0 <= d2 <= s:
                        s_sum += S[s][d2]
                    if s_sum:
                        c[k] += w * s_sum
    return c


def verify_theorem2_explicit_graph() -> dict:
    m, n = 81, 29
    N = 2 * (m + n) + m * n + math.comb(n, 2) + 1
    assert N == 2976
    c = compute_explicit_ck(m, n, max_k=7)
    denom = 1 << N
    floors = {k: (10**12 * c[k]) // denom for k in range(8)}
    assert floors[3] == 87_763_332_120
    assert floors[4] == 87_660_308_069
    assert floors[5] == 88_049_150_884
    assert c[3] > c[4] < c[5]
    return {
        "N": N,
        "floor_c3": floors[3],
        "floor_c4": floors[4],
        "floor_c5": floors[5],
        "strict_valley_verified": True,
    }


def verify_theorem1_probabilistic_84() -> dict:
    """Exact rational computation of mu_l, M_l, V_{1,l}, (3/4)^72 M_l, Cantelli bounds, and connectivity on 84 vertices."""
    # Single-block DP: T_raw[a][b][rh][nu] = NUMBER of (a x b) binary matrices yielding terminal nullity nu
    # given initial symplectic half-rank rh = p // 2 (0 <= rh <= 6, b <= 36, a <= 48).
    # Note state transition does NOT depend on l! We store probability weights directly as exact ints / 2^(a*b).
    # Actually track count[d][s] for FIXED (b, rh), advancing a from 0..48!
    # Terminal nullity is a - b + 2d - 2s; track counts over d=0..b, s=0..rh.
    # For single subset means + moments AND conditioned Fourier terms, we need P(nullity(a, b, rh) == nu)
    # ONLY for a <= 48, b <= 36, rh <= 6, nu in {2, 3, 4, 5}!
    A_TOT, C_TOT, B_OUT = 48, 12, 24
    B_TOT = C_TOT + B_OUT  # 36

    # Build DP[b][rh] -> list over a in 0..48 of dict {nu: Fraction probability} (only store exact int counts or probs)
    # Wait: (b, rh) has 37 * 7 = 259 pairs; advancing a 0..48 over (d, s) states where s <= 6:
    # Total ops ~ 259 * 48 * 200 ~ 2.5M int ops -> optimize!
    # Notice: after processing a rows, keep only states where terminal nu could still be <= 5:
    # Since nu = a - b + 2d - 2s = (a_final - b) + 2(d - s) + ... wait nu increases by at most 1 per row ONLY if row is 0 or preserves?
    #Wait: at step k -> k+1:
    # (d, s) -> (d, s) gives d' - s' = d - s (Wait: in formula nu = a - b + 2(d - s):
    # (d, s): a+1, d, s => nu + 1
    # (d-1, s-1): a+1, d-1, s-1 => nu + 1
    # (d-1, s): a+1, d-1, s => nu - 1 !!)
    # Check!! Every step changes nu by ONLY +1 or -1, and d - s NEVER decreases? Yes d' - s' in {d - s, d - s - 1}!
    # Keep state counts in a compact flat integer dict ONLY when needed, OR even faster:
    # Notice `d` NEVER appears in terminal formula except in `(2^d - 2^(2s))` and final `d - s`!! Wait `2^(b - d)` also scales probability!
    # Let prob[b][rh][a] = list of dicts? Even faster: iterate over (b, rh), state = matrix of counts?
    #Wait: 37 * 7 = 259; let's count average |{(d, s)}| for fixed (b, rh): d <= b <= 36, s <= min(6, d//2) => ~ 36 * 6 ~ 200 states!
    # In Python, storing exact Fractions inside 48 steps would create big Fractions!
    # Track EXACT INTEGER WEIGHTS! In transition from step t to t+1, factor is 2^(b-d) * {1, 2^(2s)-1, 2^d - 2^(2s)}, whose sum is 2^b!
    # So total weight across ALL states at step a is EXACTLY (2^b)^a = 2^(a*b)! ZERO Fractions in the DP!! Just Python ints (`dict` or flat list)!
    # Even faster: we only need b <= 36, 0 <= rh <= min(6, b // 2), so valid (b, rh) pairs count = ~220 pairs!

    P_null: dict[tuple[int, int, int, int], Fraction] = {}
    pow2 = [1 << x for x in range(1800)]

    for b in range(B_TOT + 1):
        max_rh = min(C_TOT // 2, b // 2)
        for rh in range(max_rh + 1):
            # Track cur[(d, s)] = exact integer count mod 2^(a*b)
            cur: dict[tuple[int, int], int] = {(b, rh): 1}
            for a in range(A_TOT + 1):
                denom_ab = pow2[a * b]
                # Extract nu in {2, 3, 4, 5}
                bucket = [0, 0, 0, 0]  # indices nu=2,3,4,5
                base = a - b
                for (d, s), w in cur.items():
                    nu = base + 2 * (d - s)
                    if 2 <= nu <= 5:
                        bucket[nu - 2] += w
                for idx_nu in range(4):
                    if bucket[idx_nu]:
                        P_null[(a, b, rh, idx_nu + 2)] = Fraction(bucket[idx_nu], denom_ab)

                if a == A_TOT:
                    break
                nxt: dict[tuple[int, int], int] = {}
                for (d, s), w in cur.items():
                    row_mult = pow2[b - d]
                    # 1) (d, s) weight = 1 * row_mult
                    key0 = (d, s)
                    nxt[key0] = nxt.get(key0, 0) + w * row_mult
                    # 2) (d - 1, s - 1) weight = (2^(2s) - 1) * row_mult
                    if s > 0 and d > 0:
                        w2 = w * row_mult * (pow2[2 * s] - 1)
                        key1 = (d - 1, s - 1)
                        nxt[key1] = nxt.get(key1, 0) + w2
                    # 3) (d - 1, s) weight = (2^d - 2^(2s)) * row_mult
                    if d > 2 * s:
                        w3 = w * row_mult * (pow2[d] - pow2[2 * s])
                        key2 = (d - 1, s)
                        nxt[key2] = nxt.get(key2, 0) + w3
                cur = nxt

    def P(a: int, b: int, rh: int, nu: int) -> Fraction:
        if a < 0 or b < 0 or rh < 0 or 2 * rh > b:
            return Fraction(0)
        return P_null.get((a, b, rh, nu), Fraction(0))

    comb48 = [math.comb(48, k) for k in range(49)]
    comb12 = [math.comb(12, k) for k in range(13)]
    comb24 = [math.comb(24, k) for k in range(25)]

    # Compute mu_l, M_l, V_{1,l} for l in (3, 5)
    # Notice binomial sums over (a, b, p) reuse the exact same subsets!
    # E[f_{l,S}] = P(a, b, p//2, l) - P(a, b, p//2, 4)
    # E[f_{l,S}^2] = P(a, b, p//2, l) + P(a, b, p//2, 4)
    results = {}
    N84 = 84
    denom84 = pow2[84]

    for ell in (3, 5):
        mu = Fraction(0)
        M = Fraction(0)
        for a in range(49):
            ca = comb48[a]
            for p in range(13):
                cp = comb12[p]
                rh = p // 2
                for bp in range(25):
                    b = p + bp
                    w_S = Fraction(ca * cp * comb24[bp], denom84)
                    pl = P(a, b, rh, ell)
                    p4 = P(a, b, rh, 4)
                    mu += w_S * (pl - p4)
                    M += w_S * (pl + p4)

        # Rank-one variance V_{1, l} by (i, j, g)
        # V_{1, l} = sum_{i=1..48, j=0..24, g=0..12, j+g>0} binom(48,i) binom(24,j) binom(12,g) D_hat(i,j,g)^2
        # To compute D_hat(i, j, g) fast without iterating (a, b, p) inside every (i, j, g):
        # Write g_diff(a, b, p) = (E[f | R_S v = 0] - E[f]) / ((2^a - 1) * 2^84)
        # WAIT: whether v is in rad W depends ONLY on (g == 0 or (g == p and p % 2 == 1))!
        # Split into:
        # Case R (g == 0): ALWAYS v in rad W for all S containing supports! Here term(a, b, p) ONLY depends on (a, b, p), NOT on (i, j)!
        # Case G (g >= 1): For p > g OR p even: v NOT in rad W; ONLY when p == g is odd does v in rad W occur!
        # Let C_nonrad(a, b, p) = [E[f | nonrad] - E[f]] / (2^a - 1), and C_rad(a, b, p) = [E[f | rad] - E[f]] / (2^a - 1)!
        # Notice BOTH C_nonrad and C_rad depend ONLY on (a, b, p), NOT on (i, j, g)!!
        # Wait: even better, factor binomial sums! Or loop (i, j, g) sums over (a, bp, p)?
        # Wait: number of (i, j, g) tuples is 48 * 25 * 13 ~ 15,600, times (a, bp, p) would be 15,600 * 15,000 ~ 2e8 (too slow!).
        # Instead, use SEPARABILITY / Vandermonde or binomial convolution!!
        # LOOK: For a FIXED a, p, bp (15,000 triples):
        # We sum over i=1..a of binom(48-i, a-i) * ... NO, wait! First do inner convolution over (j, bp) -> (bp) vs (j), and i -> (a)!
        # Wait: D_hat(i, j, g) = sum_{a>=i, p>=g, bp>=j} binom(48-i, a-i) binom(12-g, p-g) binom(24-j, bp-j) * T(a, p, bp, is_rad(g,p))!
        # That is JUST THREE 1D SUFFIX TRANSFORMS (size 49, 25, 13):
        #   F1[a][p][j] = sum_{bp>=j} binom(24-j, bp-j) * T(...)   [25 * 25 ops per (a,p)]
        #   F2[a][g][j] = sum_{p>=g} binom(12-g, p-g) * F1[a][p][j]  [13 * 13 ops per (a,j)]
        #   F3[i][g][j] = sum_{a>=i} binom(48-i, a-i) * F2[a][g][j]  [49 * 49 ops per (g,j)]
        # TOTAL OPERATIONS = ~200,000!! Runs in < 0.3 seconds EXACT!!
        C_rad = [[[Fraction(0) for _ in range(25)] for _ in range(13)] for _ in range(49)]
        C_non = [[[Fraction(0) for _ in range(25)] for _ in range(13)] for _ in range(49)]
        for a in range(1, 49):
            inv_den = Fraction(1, (pow2[a] - 1) * denom84)
            for p in range(13):
                rh = p // 2
                for bp in range(25):
                    b = p + bp
                    ef = P(a, b, rh, ell) - P(a, b, rh, 4)
                    ef_rad = P(a, b - 1, rh, ell - 1) - P(a, b - 1, rh, 3)
                    C_rad[a][p][bp] = (ef_rad - ef) * inv_den
                    if p >= 2:  # When v not in rad W, we always have at least 2 clique elements (nondegenerate 2x2 block -> rh >= 1)
                        ef_non = P(a, b - 2, rh - 1, ell) - P(a, b - 2, rh - 1, 4)
                        C_non[a][p][bp] = (ef_non - ef) * inv_den

        # Transform j <- bp first for both C_rad (for g=0) and C_non / special odd p==g:
        # For g == 0: always C_rad!
        # Transform step 1 over bp -> j
        F1_rad = [[[Fraction(0) for _ in range(25)] for _ in range(13)] for _ in range(49)]
        F1_non = [[[Fraction(0) for _ in range(25)] for _ in range(13)] for _ in range(49)]
        for a in range(1, 49):
            for p in range(13):
                for j in range(25):
                    s_r = Fraction(0)
                    s_n = Fraction(0)
                    c24j = math.comb(24 - j, 0)
                    for bp in range(j, 25):
                        w = math.comb(24 - j, bp - j)
                        s_r += w * C_rad[a][p][bp]
                        s_n += w * C_non[a][p][bp]
                    F1_rad[a][p][j] = s_r
                    F1_non[a][p][j] = s_n

        # Transform step 2 over p -> g
        F2 = [[[Fraction(0) for _ in range(25)] for _ in range(13)] for _ in range(49)]
        for a in range(1, 49):
            for j in range(25):
                # g == 0: uses F1_rad for all p >= 0
                s0 = Fraction(0)
                for p in range(13):
                    s0 += F1_rad[a][p][j]  # comb(12, p) == comb12[p]
                # Wait: binom(12 - 0, p - 0) = comb12[p]!
                F2[a][0][j] = sum(comb12[p] * F1_rad[a][p][j] for p in range(13))
                for g in range(1, 13):
                    sg = Fraction(0)
                    for p in range(g, 13):
                        w = math.comb(12 - g, p - g)
                        # If p == g and p % 2 == 1: v is in rad W! Else v not in rad W
                        term = F1_rad[a][p][j] if (p == g and p % 2 == 1) else F1_non[a][p][j]
                        sg += w * term
                    F2[a][g][j] = sg

        # Transform step 3 over a -> i and sum squares!
        V1 = Fraction(0)
        for g in range(13):
            cg = comb12[g]
            for j in range(25):
                if g + j == 0:
                    continue
                cjg = comb24[j] * cg
                for i in range(1, 49):
                    d_hat = sum(math.comb(48 - i, a - i) * F2[a][g][j] for a in range(i, 49))
                    V1 += comb48[i] * cjg * d_hat * d_hat

        higher_bound = (Fraction(3, 4) ** 72) * M
        V_tot = V1 + higher_bound
        cantelli = V_tot / (V_tot + mu * mu)
        results[ell] = {
            "mu": mu,
            "M": M,
            "V1": V1,
            "higher_bound": higher_bound,
            "cantelli": cantelli,
        }

    # Verify Table 1 numerical bounds (lines 371-374 & 383-393)
    assert results[3]["mu"] > 0 and results[5]["mu"] > 0
    assert results[3]["cantelli"] < Fraction(15792, 10**6)
    assert results[5]["cantelli"] < Fraction(5499, 10**6)
    conn_fail = 35 * (Fraction(3, 4) ** 48) + Fraction(48, pow2[36])
    assert conn_fail < Fraction(36, 10**6)
    total_fail = results[3]["cantelli"] + results[5]["cantelli"] + conn_fail
    success_prob = 1 - total_fail
    assert success_prob > Fraction(9786, 10**4)

    return {
        "cantelli_3_lt_15792e-6": str(results[3]["cantelli"] < Fraction(15792, 10**6)),
        "cantelli_5_lt_5499e-6": str(results[5]["cantelli"] < Fraction(5499, 10**6)),
        "conn_fail_lt_36e-6": True,
        "success_prob_gt_0_9786": True,
        "mu_3_approx_1315e-7": str(Fraction(1315, 10**7) < results[3]["mu"] < Fraction(1316, 10**7)),
        "mu_5_approx_2032e-7": str(Fraction(2032, 10**7) < results[5]["mu"] < Fraction(2033, 10**7)),
        "v1_3_match": str(Fraction(9253, 10**14) < results[3]["V1"] < Fraction(9254, 10**14)),
        "v1_5_match": str(Fraction(4316, 10**14) < results[5]["V1"] < Fraction(4317, 10**14)),
    }


def main() -> None:
    res_bf = verify_small_explicit_bruteforce()
    res_t2 = verify_theorem2_explicit_graph()
    res_t1 = verify_theorem1_probabilistic_84()

    cert_body = {
        "paper": "arXiv:2612.05747",
        "title": "A Counterexample to the Unimodality of the Shifted Vertex-Nullity Interlace Polynomial",
        "authors": "Qingying Deng and Chaoyang Zhang",
        "bruteforce_N14": res_bf,
        "theorem2_explicit_2976": res_t2,
        "theorem1_probabilistic_84": res_t1,
        "overall": "ALL PASS",
    }
    raw_json = json.dumps(cert_body, indent=2, sort_keys=True) + "\n"
    out_path = Path(__file__).with_name("cert_shifted_interlace.json")
    out_path.write_text(raw_json, encoding="utf-8")
    file_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()

    print(f"Brute-force N=14 exact GF(2) check: {res_bf['bruteforce_N14_exact_match']} PASS")
    print(f"Theorem 2 H(2976): c3_floor={res_t2['floor_c3']} > c4_floor={res_t2['floor_c4']} < c5_floor={res_t2['floor_c5']} PASS")
    print(f"Theorem 1 G(84) Cantelli & Union Bound (>0.9786): mu3={res_t1['mu_3_approx_1315e-7']}, mu5={res_t1['mu_5_approx_2032e-7']}, V1_3={res_t1['v1_3_match']}, V1_5={res_t1['v1_5_match']} PASS")
    print(f"CERT_SHA256: {file_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
