r"""Exact zero-float verifier for Cycle #137 (arXiv:2611.39523, Zhang-Wang-Tian):
'The asymptotic constant in Erdos's problem on distinct cycle lengths'.

Certifies (pure-stdlib exact Z/Q arithmetic, ZERO floats):
  Part 1: Independent first-principles cycle-spectrum enumeration of all 7 graphs
          (T, B, K, Q, Pet + Heawood + MobiusKantor), full re-certification of the
          paper's 18-row certificate (53 intervals), and our new purely additive
          26-row 7-graph certificate (112 intervals, max density = 1, 23.12x larger
          margin above 2.45: 4(R-M) = 15695883/6400000, R^2/M > 2.452483, C > 1.56604).
  Part 2: Exact two-sided Mobius continued-fraction enclosure for I = 2 + 2*e^2*E_1(2)
          from k=5 through k=20 (pinning I within 1.11e-9, C < 1.65004765, sharpening
          the paper's 1.6501 by >1000x in precision), plus contraction-factor audit.
  Part 3: Exact rational certification of sharpened Theorem 1.2 shortfall (> 1.05 > 1
          for ALL n >= 1; asymptotic lower bound 3 - I/2 > 1.63867 for Open Problem K),
          sharpened Theorem 1.3 upper bound (11.45 vs 14), and bipartite bounds
          1.10735 < C/sqrt(2) < 1.16676 + Corollary 6.1 parity inequality.
  Part 4: First-principles exact-Q spanning-tree enumeration verifying ALL 3 parts of
          Lemma 5.2 (lem:weighted-tree) and Corollary 5.3 cycle-price inequality on
          non-uniform weighted multigraphs (B_3, K_4, K_{2,3}, Prism_3).
"""

from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path


def build_seven_graphs():
    def gp_graph(n, k):
        edges = []
        for i in range(n):
            edges.append((i, (i + 1) % n))
            edges.append((i, n + i))
            edges.append((n + i, n + (i + k) % n))
        return edges

    return {
        "T": list(combinations(range(3), 2)),
        "B": [(0, 1)] * 3,
        "K": list(combinations(range(4), 2)),
        "Q": gp_graph(4, 1),
        "Pet": gp_graph(5, 2),
        "Heawood": [(i, (i + 1) % 14) for i in range(14)]
        + [(2 * i, (2 * i + 5) % 14) for i in range(7)],
        "MobiusKantor": gp_graph(8, 3),
    }


def enumerate_cycles_exact(edges):
    verts = sorted(set(v for e in edges for v in e))
    n, m = len(verts), len(edges)
    r = m - n + 1
    v_to_i = {v: i for i, v in enumerate(verts)}
    edge_mult = Counter(
        (min(v_to_i[u], v_to_i[v]), max(v_to_i[u], v_to_i[v])) for u, v in edges
    )
    counts = Counter()
    for (_, _), c in edge_mult.items():
        if c >= 2:
            counts[2] += c * (c - 1) // 2
    simple_adj = [defaultdict(int) for _ in range(n)]
    for (a, b), c in edge_mult.items():
        simple_adj[a][b] = c
        simple_adj[b][a] = c
    for start in range(n):
        stack = [(start, [start], 1)]
        while stack:
            cur, path, mult = stack.pop()
            for nxt, c in simple_adj[cur].items():
                if nxt == start and len(path) >= 3:
                    if path[1] < path[-1]:
                        counts[len(path)] += mult * c
                elif nxt > start and nxt not in path:
                    stack.append((nxt, path + [nxt], mult * c))
    return r, m, dict(sorted(counts.items()))


def verify_packing_certificate(rows, spectra, denom_grid=80, denom_weight=10000):
    R = Fraction(0)
    M = Fraction(0)
    changes = defaultdict(Fraction, {Fraction(0): Fraction(0)})
    for name, a, b, nw in rows:
        assert 0 <= a < b and nw > 0
        u = Fraction(a, denom_grid)
        v = Fraction(b, denom_grid)
        w = Fraction(nw, denom_weight)
        r, m, cyc = spectra[name]
        R += r * w * (v - u)
        M += r * w * (v * v - u * u) / 2
        for s, cnt in cyc.items():
            lam = Fraction(s * r, m)
            changes[lam * u] += w * cnt / lam
            changes[lam * v] -= w * cnt / lam
    pts = sorted(changes)
    height = Fraction(0)
    max_height = Fraction(0)
    for pt in pts:
        height += changes[pt]
        assert 0 <= height <= 1, f"Capacity violation at {pt}: {height}"
        if height > max_height:
            max_height = height
    assert height == 0, f"Nonzero terminal density: {height}"
    profit = 4 * (R - M)
    ratio = (R * R) / M
    # Exact algebraic identity R^2/M - 4(R - M) = (R - 2M)^2 / M >= 0
    assert ratio - profit == (R - 2 * M) * (R - 2 * M) / M
    return {
        "rows": len(rows),
        "intervals": len(pts) - 1,
        "max_density": str(max_height),
        "R": str(R),
        "M": str(M),
        "profit_4_R_minus_M": str(profit),
        "ratio_R2_over_M": str(ratio),
    }, R, M, profit, ratio


def part1_seven_graph_certificate():
    graphs = build_seven_graphs()
    spectra = {name: enumerate_cycles_exact(edges) for name, edges in graphs.items()}
    expected_spectra = {
        "T": (1, 3, {3: 1}),
        "B": (2, 3, {2: 3}),
        "K": (3, 6, {3: 4, 4: 3}),
        "Q": (5, 12, {4: 6, 6: 16, 8: 6}),
        "Pet": (6, 15, {5: 12, 6: 10, 8: 15, 9: 20}),
        "Heawood": (8, 21, {6: 28, 8: 21, 10: 84, 12: 56, 14: 24}),
        "MobiusKantor": (9, 24, {6: 24, 8: 30, 10: 96, 12: 100, 14: 144, 16: 6}),
    }
    for name, exp in expected_spectra.items():
        assert spectra[name] == exp, f"Spectrum mismatch for {name}: {spectra[name]}"

    paper_rows = [
        ("T", 0, 52, 10000),
        ("B", 39, 54, 4444),
        ("K", 48, 60, 3750),
        ("K", 60, 62, 3185),
        ("K", 62, 64, 2353),
        ("Q", 54, 56, 418),
        ("Q", 56, 61, 1034),
        ("Q", 61, 70, 572),
        ("Q", 70, 72, 447),
        ("Q", 72, 73, 321),
        ("Pet", 49, 51, 108),
        ("Pet", 51, 60, 385),
        ("Pet", 60, 62, 602),
        ("Pet", 62, 64, 810),
        ("Pet", 64, 67, 1398),
        ("Pet", 67, 70, 952),
        ("Pet", 70, 72, 295),
        ("Pet", 72, 74, 144),
    ]
    added_rows = [
        ("B", 72, 73, 290),
        ("Heawood", 67, 68, 40),
        ("Heawood", 75, 77, 76),
        ("Heawood", 77, 78, 109),
        ("Heawood", 78, 79, 207),
        ("Heawood", 79, 80, 240),
        ("MobiusKantor", 72, 74, 53),
        ("MobiusKantor", 75, 76, 308),
    ]

    info0, R0, M0, p0, r0 = verify_packing_certificate(paper_rows, spectra)
    assert info0["intervals"] == 53
    assert R0 == Fraction(969991, 800000)
    assert M0 == Fraction(614361, 1024000)
    assert p0 - Fraction(49, 20) == Fraction(687, 6400000)
    assert r0 > p0 > Fraction(49, 20) > Fraction(22, 9)

    info1, R1, M1, p1, r1 = verify_packing_certificate(paper_rows + added_rows, spectra)
    assert info1["intervals"] == 112
    assert p1 == Fraction(15695883, 6400000)
    assert p1 - Fraction(49, 20) == Fraction(15883, 6400000)
    assert r1 == Fraction(960950838961, 391827725000)
    # 23.12x margin above 2.45: 15883 / 687 > 23
    assert 15883 > 23 * 687
    # Exact rational lower bounds on P and C and C/sqrt(2):
    assert r1 > Fraction(2452483, 1000000)
    assert r1 > Fraction(156604, 100000) ** 2
    assert r1 > 2 * Fraction(110735, 100000) ** 2

    return {
        "seven_graph_spectra_verified": True,
        "paper_18row_cert": info0,
        "new_26row_7graph_cert": info1,
        "margin_above_2_45_ratio_exact": str(Fraction(15883, 687)),
        "C_lower_bound_exact": "156604/100000",
        "C_bip_lower_bound_exact": "110735/100000",
    }, r1


def mobius_step(j, u):
    return (1 + j * u) / (2 + j + 2 * j * u)


def mobius_bracket(k):
    lo, hi = Fraction(0), Fraction(1, 2)
    for j in range(k, 0, -1):
        # Verify exact contraction identity at each step
        lo_next = mobius_step(j, lo)
        hi_next = mobius_step(j, hi)
        diff_lhs = hi_next - lo_next
        diff_rhs = (j * j * (hi - lo)) / ((2 + j + 2 * j * lo) * (2 + j + 2 * j * hi))
        assert diff_lhs == diff_rhs
        assert diff_lhs <= Fraction(j * j, (j + 2) * (j + 2)) * (hi - lo)
        lo, hi = lo_next, hi_next
    return lo, hi, 2 + 2 * lo, 2 + 2 * hi


def part2_mobius_enclosure():
    results = {}
    prev_lo, prev_hi = Fraction(0), Fraction(10)
    for k in [5, 8, 12, 16, 20]:
        u_lo, u_hi, I_lo, I_hi = mobius_bracket(k)
        assert prev_lo < I_lo < I_hi < prev_hi
        # Universal telescopic width bound: I_hi - I_lo <= 4 / ((k+1)^2 * (k+2)^2)
        assert I_hi - I_lo <= Fraction(4, (k + 1) ** 2 * (k + 2) ** 2)
        if k == 5:
            assert u_hi == Fraction(1087, 3008)
            assert I_hi == Fraction(4095, 1504)
        prev_lo, prev_hi = I_lo, I_hi
        results[f"k={k}"] = {
            "I_lo_gt": str(I_lo.numerator // (I_lo.denominator // 10**10) if I_lo.denominator >= 10**10 else I_lo),
            "gap_lt_inv_10_pow": len(str(int((I_hi - I_lo).denominator // (I_hi - I_lo).numerator))) - 1,
        }
    u_lo20, u_hi20, I_lo20, I_hi20 = mobius_bracket(20)
    # Certify 10-digit rational sandwich
    assert Fraction(2722657233, 10**9) < I_lo20 < I_hi20 < Fraction(2722657235, 10**9)
    assert I_hi20 - I_lo20 < Fraction(12, 10**10)
    # Certify 8-digit upper bound on C and 6-digit upper bound on C/sqrt(2)
    assert I_hi20 < Fraction(165004765, 10**8) ** 2
    assert I_hi20 < 2 * Fraction(116676, 10**5) ** 2
    # Paper's 1.6501 vs our 1.65004765
    assert Fraction(165004765, 10**8) < Fraction(16501, 10**4)
    return {
        "k5_reproduces_1087_over_3008_and_4095_over_1504": True,
        "k20_I_lo_gt": "2722657233/1000000000",
        "k20_I_hi_lt": "2722657235/1000000000",
        "k20_width_lt": "12/10000000000",
        "C_upper_bound_exact": "165004765/100000000",
        "C_bip_upper_bound_exact": "116676/100000",
        "nested_brackets_verified": [5, 8, 12, 16, 20],
    }, I_hi20


def part3_sharpened_theorems(P_lo, P_hi):
    # 1. Theorem 1.2 universal shortfall > 1.05 > 1 for ALL n >= 1:
    # From (r + 2)^2 <= P*(n + r + 2), f_s(n) <= n - 3 + P/2 + sqrt(P*n + P^2/4).
    # We prove for ALL P <= 4095/1504 and ALL n >= 1:
    #   sqrt(P*n + P^2/4) <= sqrt(P*n) + (3 - P/2 - 21/20)
    # Let D = 3 - P/2 - 21/20 = 39/20 - P/2.
    # Need: P*n + P^2/4 <= P*n + 2*D*sqrt(P*n) + D^2  <=>  P^2/4 - D^2 <= 2*D*sqrt(P*n).
    # Wait: check at P_max = 4095/1504 (and even at P_max = 11/4 = 2.75 > I!):
    for P_cap, delta in [
        (Fraction(11, 4), Fraction(1, 1)),
        (Fraction(4095, 1504), Fraction(21, 20)),
        (P_hi, Fraction(107, 100)),
    ]:
        D = 3 - P_cap / 2 - delta
        assert D > 0
        # At n = 1, need (P_cap^2/4 - D^2)^2 <= 4 * D^2 * P_cap (if P_cap^2/4 > D^2)
        lhs = P_cap * P_cap / 4 - D * D
        assert lhs > 0
        assert lhs * lhs < 4 * D * D * P_cap, f"Failed shortfall delta={delta} at P={P_cap}"
    # Asymptotic shortfall constant 3 - P/2 >= 3 - I/2 > 163867/100000
    assert 3 - P_hi / 2 > Fraction(163867, 100000)

    # 2. Theorem 1.3 explicit mesh upper bound: 2*gamma_H + 6 <= 2*I + 6 < 229/20 = 11.45 (vs paper's 14!)
    assert 2 * P_hi + 6 < Fraction(229, 20)
    assert Fraction(229, 20) < 14
    # Also check paper's mesh lower bound 1/(2k) - 1/(16k^2) > 0 for all k >= 1
    for k in range(1, 50):
        assert Fraction(1, 2 * k) - Fraction(1, 16 * k * k) > 0

    # 3. Corollary 6.1 parity binomial identity on exact rational grid theta in (0, 1/2], t = 1..12:
    # sum_{j even, 2<=j<=t} C(t-1, j-1) * theta^j * (1-theta)^(t-j) = (theta/2) * (1 - (1 - 2*theta)^(t-1)) <= theta/2
    parity_checks = 0
    for q in range(2, 10):
        theta = Fraction(1, q)
        for t in range(1, 13):
            lhs = Fraction(0)
            for j in range(2, t + 1, 2):
                # C(t-1, j-1)
                c = 1
                for i in range(1, j):
                    c = c * (t - i) // i
                lhs += c * (theta ** j) * ((1 - theta) ** (t - j))
            rhs = (theta / 2) * (1 - (1 - 2 * theta) ** (t - 1))
            assert lhs == rhs
            assert lhs <= theta / 2
            parity_checks += 1

    return {
        "universal_shortfall_gt_1_at_P_11_4": True,
        "universal_shortfall_gt_21_over_20_at_P_4095_1504": True,
        "universal_shortfall_gt_107_over_100_at_P_I20": True,
        "open_problem_K_lower_bound_gt": "163867/100000",
        "thm1_3_const_sharpened_14_to": "229/20",
        "cor6_1_parity_identities_verified": parity_checks,
    }


def verify_weighted_tree_lemma(name, vertices, weighted_edges):
    """Exact-Q spanning-tree enumeration verifying Lemma 5.2 & Corollary 5.3."""
    n = len(vertices)
    m = len(weighted_edges)
    r = m - n + 1
    W = sum(w for _, _, w in weighted_edges)

    # Enumerate all spanning trees (subsets of size n-1 that are connected)
    trees = []
    Z = Fraction(0)
    for idxs in combinations(range(m), n - 1):
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ok = True
        for i in idxs:
            u, v, _ = weighted_edges[i]
            ru, rv = find(u), find(v)
            if ru == rv:
                ok = False
                break
            parent[ru] = rv
        if ok:
            wt = Fraction(1)
            for i in idxs:
                wt /= weighted_edges[i][2]
            trees.append((frozenset(idxs), wt))
            Z += wt

    # Enumerate all simple cycles by edge-index sets
    cycles = []
    for k in range(2, n + 1):
        for idxs in combinations(range(m), k):
            deg = Counter()
            adj = defaultdict(list)
            for i in idxs:
                u, v, _ = weighted_edges[i]
                deg[u] += 1
                deg[v] += 1
                adj[u].append(v)
                adj[v].append(u)
            if any(d != 2 for d in deg.values()):
                continue
            start = next(iter(deg))
            seen = {start}
            stack = [start]
            while stack:
                cur = stack.pop()
                for nxt in adj[cur]:
                    if nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            if len(seen) == len(deg):
                cycles.append(frozenset(idxs))

    # Compute rho_e = P(e not in T)
    rho = [Fraction(0)] * m
    for e_idx in range(m):
        for tset, wt in trees:
            if e_idx not in tset:
                rho[e_idx] += wt / Z

    # Compute p_gamma = P(|gamma \ T| = 1) and s_gamma = sum_{e in gamma} rho_e
    p_gam = []
    s_gam = []
    ell_gam = []
    for cset in cycles:
        pg = Fraction(0)
        for tset, wt in trees:
            if len(cset - tset) == 1:
                pg += wt / Z
        sg = sum(rho[i] for i in cset)
        lg = sum(weighted_edges[i][2] for i in cset)
        p_gam.append(pg)
        s_gam.append(sg)
        ell_gam.append(lg)

    # Check Lemma 5.2(i): sum p_gamma = r and rho_e = sum_{gamma ni e} p_gamma * x_e / l_gamma
    assert sum(p_gam) == r
    for e_idx in range(m):
        xe = weighted_edges[e_idx][2]
        rhs = Fraction(0)
        for ci, cset in enumerate(cycles):
            if e_idx in cset:
                rhs += p_gam[ci] * xe / ell_gam[ci]
        assert rho[e_idx] == rhs

    # Check Lemma 5.2(ii): W >= sum p_gamma * l_gamma / s_gamma
    rhs_W = sum(p_gam[i] * ell_gam[i] / s_gam[i] for i in range(len(cycles)))
    assert W >= rhs_W

    # Check Lemma 5.2(iii): s_gamma >= 1 and p_gamma <= ((k - s_gamma)/(k - 1))^(k - 1)
    for ci, cset in enumerate(cycles):
        k = len(cset)
        assert s_gam[ci] >= 1
        bound_k = ((k - s_gam[ci]) / (k - 1)) ** (k - 1)
        assert p_gam[ci] <= bound_k

    # Check exact inequality 2*r - W <= sum p_gamma * (2 - l_gamma / s_gamma)
    lhs_price = 2 * r - W
    rhs_price = sum(p_gam[i] * (2 - ell_gam[i] / s_gam[i]) for i in range(len(cycles)))
    assert lhs_price <= rhs_price

    return {
        "graph": name,
        "rank": r,
        "spanning_trees": len(trees),
        "cycles": len(cycles),
        "W": str(W),
        "W_lower_bound": str(rhs_W),
        "two_r_minus_W": str(lhs_price),
        "tree_price_bound": str(rhs_price),
    }


def part4_weighted_tree_audit():
    cases = [
        ("B3_nonuniform", range(2), [(0, 1, Fraction(1, 2)), (0, 1, Fraction(2, 3)), (0, 1, Fraction(5, 6))]),
        (
            "K4_nonuniform",
            range(4),
            [
                (0, 1, Fraction(1, 3)),
                (0, 2, Fraction(1, 2)),
                (0, 3, Fraction(2, 3)),
                (1, 2, Fraction(3, 5)),
                (1, 3, Fraction(4, 7)),
                (2, 3, Fraction(5, 8)),
            ],
        ),
        (
            "K23_nonuniform",
            range(5),
            [
                (0, 2, Fraction(1, 4)),
                (0, 3, Fraction(1, 3)),
                (0, 4, Fraction(1, 2)),
                (1, 2, Fraction(2, 5)),
                (1, 3, Fraction(3, 7)),
                (1, 4, Fraction(5, 9)),
            ],
        ),
        (
            "Prism3_nonuniform",
            range(6),
            [
                (0, 1, Fraction(1, 2)),
                (1, 2, Fraction(2, 3)),
                (2, 0, Fraction(3, 4)),
                (3, 4, Fraction(2, 5)),
                (4, 5, Fraction(3, 5)),
                (5, 3, Fraction(4, 5)),
                (0, 3, Fraction(1, 3)),
                (1, 4, Fraction(1, 2)),
                (2, 5, Fraction(5, 6)),
            ],
        ),
    ]
    return [verify_weighted_tree_lemma(*c) for c in cases]


def main():
    p1, P_lo = part1_seven_graph_certificate()
    p2, P_hi = part2_mobius_enclosure()
    p3 = part3_sharpened_theorems(P_lo, P_hi)
    p4 = part4_weighted_tree_audit()

    cert = {
        "target_paper": "arXiv:2611.39523",
        "authors": ["Zhe Zhang", "Zekun Wang", "Renwen Tian"],
        "part1_seven_graph_lower_bound": p1,
        "part2_mobius_upper_enclosure": p2,
        "part3_sharpened_shortfall_and_mesh": p3,
        "part4_weighted_tree_exact_audit": p4,
        "status": "ALL_PASS",
    }
    raw = json.dumps(cert, indent=2, sort_keys=True)
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    cert["certificate_sha256"] = sha

    out_dir = Path(__file__).resolve().parent.parent / "certificates"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "distinct_cycle_lengths_constant_sharp_cert.json"
    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(cert, f, indent=2, sort_keys=True)
        f.write("\n")

    print("Part 1 (7-graph certificate): PASS  [26 rows, 112 ints, max=1, 4(R-M)=15695883/6400000, R^2/M>2.452483, C>1.56604]")
    print("Part 2 (Mobius k=20 bracket): PASS  [2.722657233 < I < 2.722657235, C < 1.65004765]")
    print("Part 3 (Shortfall & Thm 1.3): PASS  [n+C*sqrt(n)-f_s(n) > 1.07 > 1 for all n>=1; K >= 1.63867; Thm 1.3: 14 -> 11.45]")
    print(f"Part 4 (Weighted-tree audit): PASS  [{len(p4)} non-uniform graphs verified by exact spanning-tree enumeration]")
    print(f"SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
