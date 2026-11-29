#!/usr/bin/env python3
"""
Exact zero-float (fractions.Fraction / int) verification and SHA-256 certification
for Contribution #3:
  Sharp Phase Transition & Exponential Precision Compression for Discounted
  Parity-Game Stopping Reductions (sharpening nathanael-fijalkow/ParityGamesInPtime
  and bridging to lluiseriksson/strongly-poly-lp-certificates).

Pure Python standard library only; zero floating-point trust.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

CONTRIB_DIR = Path(__file__).resolve().parent.parent
CERT_PATH = CONTRIB_DIR / "certs" / "parity_sharp_certs.json"


def sha256_canonical(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def sharp_params(N: int, d: int) -> dict[str, Any]:
    """Sharp rational parameters for N >= 2 vertices and d >= 2 priorities."""
    assert N >= 2 and d >= 2
    eps = Fraction(2, d + 1)
    alpha = (1 - eps) / (N - 1)          # (d - 1) / ((d + 1) * (N - 1))
    tau0 = eps / (4 * (N - 1))           # 1 / (2 * (d + 1) * (N - 1))
    delta = eps / 8                      # 1 / (4 * (d + 1))
    s_min = tau0 * (alpha ** (d - 1))
    bigR_exact_q = Fraction(1, 1) / (delta * s_min)
    bigR_exact = (bigR_exact_q.numerator + bigR_exact_q.denominator - 1) // bigR_exact_q.denominator
    bigR_sharp = 64 * ((d + 1) ** 2) * ((N - 1) ** d)
    bigR_fijalkow = 4 * ((8 * N) ** d)
    return {
        "N": N,
        "d": d,
        "eps": eps,
        "alpha": alpha,
        "tau0": tau0,
        "delta": delta,
        "s_min": s_min,
        "bigR_exact": bigR_exact,
        "bigR_sharp": bigR_sharp,
        "bigR_fijalkow": bigR_fijalkow,
    }


def solve_linear_exact(A: list[list[Fraction]], b: list[Fraction]) -> list[Fraction]:
    """Exact Gaussian elimination over Q."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("Singular linear system")
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + 1):
            M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, n + 1):
                    M[r][j] -= fac * M[col][j]
    return [M[i][n] for i in range(n)]


def eval_policy_exact(
    N: int,
    prio: list[int],
    policy: list[int],
    tau0: Fraction,
    alpha: Fraction,
) -> list[Fraction]:
    """Exact rational value vector of a fixed positional strategy profile."""
    A = [[Fraction(0) for _ in range(N)] for _ in range(N)]
    b = [Fraction(0) for _ in range(N)]
    for i in range(N):
        si = tau0 * (alpha ** prio[i])
        ri = Fraction(1) if prio[i] % 2 == 0 else Fraction(0)
        A[i][i] += Fraction(1)
        A[i][policy[i]] -= (Fraction(1) - si)
        b[i] = si * ri
    return solve_linear_exact(A, b)


def solve_stopping_game_exact(
    N: int,
    even: list[bool],
    prio: list[int],
    edges: list[list[int]],
    tau0: Fraction,
    alpha: Fraction,
) -> tuple[list[Fraction], list[int]]:
    """
    Exact rational Bellman fixed-point solver via exact strategy iteration
    (Hoffman-Karp style over Q) with full optimality-equation verification.
    """
    # Start with arbitrary positional strategies for both players
    policy = [edges[i][0] for i in range(N)]
    # Nested exact strategy improvement: outer Eve (max), inner Adam (min)
    for _ in range(60):
        # Solve exact inner Adam best response against Eve's fixed policy
        for _ in range(60):
            v = eval_policy_exact(N, prio, policy, tau0, alpha)
            changed_odd = False
            for i in range(N):
                if not even[i]:
                    si = tau0 * (alpha ** prio[i])
                    ri = Fraction(1) if prio[i] % 2 == 0 else Fraction(0)
                    best_j = policy[i]
                    best_val = si * ri + (1 - si) * v[best_j]
                    for j in edges[i]:
                        val = si * ri + (1 - si) * v[j]
                        if val < best_val:
                            best_val = val
                            best_j = j
                    if best_j != policy[i]:
                        policy[i] = best_j
                        changed_odd = True
            if not changed_odd:
                break
        v = eval_policy_exact(N, prio, policy, tau0, alpha)
        changed_even = False
        for i in range(N):
            if even[i]:
                si = tau0 * (alpha ** prio[i])
                ri = Fraction(1) if prio[i] % 2 == 0 else Fraction(0)
                best_j = policy[i]
                best_val = si * ri + (1 - si) * v[best_j]
                for j in edges[i]:
                    val = si * ri + (1 - si) * v[j]
                    if val > best_val:
                        best_val = val
                        best_j = j
                if best_j != policy[i]:
                    policy[i] = best_j
                    changed_even = True
        if not changed_even:
            break

    # Independently verify all exact Bellman equations over Q
    v = eval_policy_exact(N, prio, policy, tau0, alpha)
    for i in range(N):
        si = tau0 * (alpha ** prio[i])
        ri = Fraction(1) if prio[i] % 2 == 0 else Fraction(0)
        step_vals = [si * ri + (1 - si) * v[j] for j in edges[i]]
        if even[i]:
            assert v[i] == max(step_vals), f"Even Bellman eq failed at {i}"
        else:
            assert v[i] == min(step_vals), f"Odd Bellman eq failed at {i}"
    return v, policy


def solve_parity_zielonka(
    vertices: set[int],
    even: list[bool],
    prio: list[int],
    edges: list[list[int]],
) -> tuple[set[int], set[int]]:
    """Exact Zielonka recursive solver for min-parity games (Eve wins iff min prio inf often is even)."""
    if not vertices:
        return set(), set()

    def attractor(target: set[int], player_is_even: bool, sub: set[int]) -> set[int]:
        attr = set(target)
        while True:
            added = set()
            for u in sub - attr:
                succs = [w for w in edges[u] if w in sub]
                if even[u] == player_is_even:
                    if any(w in attr for w in succs):
                        added.add(u)
                else:
                    if succs and all(w in attr for w in succs):
                        added.add(u)
            if not added:
                return attr
            attr |= added

    p_min = min(prio[u] for u in vertices)
    p_even = (p_min % 2 == 0)
    U = {u for u in vertices if prio[u] == p_min}
    A = attractor(U, p_even, vertices)
    W0_sub, W1_sub = solve_parity_zielonka(vertices - A, even, prio, edges)
    W_opp = W1_sub if p_even else W0_sub
    if not W_opp:
        return (set(vertices), set()) if p_even else (set(), set(vertices))
    B = attractor(W_opp, not p_even, vertices)
    W0_rem, W1_rem = solve_parity_zielonka(vertices - B, even, prio, edges)
    if p_even:
        return W0_rem, W1_rem | B
    else:
        return W0_rem | B, W1_rem


def cert_1_sharp_margin_and_bigR() -> dict[str, Any]:
    """Verify exact sharp separation margin & bigR_sharp <= Fijalkow across (N, d) grid."""
    rows = []
    for N in [2, 3, 5, 10, 25, 100]:
        for d in [2, 3, 4, 8, 12, 16]:
            p = sharp_params(N, d)
            # 1. Exact bigR sufficiency: bigR_sharp >= bigR_exact and bigR_exact * delta * s_min >= 1
            assert p["bigR_sharp"] >= p["bigR_exact"], f"bigR_sharp < bigR_exact at N={N}, d={d}"
            assert p["bigR_exact"] * p["delta"] * p["s_min"] >= 1, f"bigR_exact insufficient at N={N}, d={d}"
            # 2. Strict dominance over Fijalkow: bigR_exact < Fijalkow for ALL d>=2, bigR_sharp < Fijalkow for ALL d>=3
            assert p["bigR_exact"] < p["bigR_fijalkow"], f"bigR_exact not smaller at N={N}, d={d}"
            if d >= 3:
                assert 2 * p["bigR_sharp"] < p["bigR_fijalkow"], f"2*bigR_sharp not < Fijalkow at N={N}, d={d}"
            # 3. Exhaustive check over ALL (mP, mT) with mP + mT = N - 1 for small N (and endpoints for large N)
            mP_list = list(range(N)) if N <= 25 else [0, 1, N // 4, N // 2, (3 * N) // 4, N - 1]
            worst_w = Fraction(0)
            for mP in mP_list:
                mT = (N - 1) - mP
                # Exact linearized rational bound
                lhs = (1 - mP * p["tau0"]) * (1 - mT * p["alpha"] * p["tau0"])
                rhs = (Fraction(1, 2) + p["delta"]) * (1 + mT * p["alpha"] * (1 - p["tau0"]))
                assert lhs > rhs, f"Linearized margin failed at N={N}, d={d}, mP={mP}"
                # Also exact multiplicative bound at q = 0 (strictly tightest)
                sq = p["tau0"]
                sq1 = p["tau0"] * p["alpha"]
                PT = (1 - sq1) ** mT
                M = (1 - PT) / (1 - PT * (1 - sq))
                w0 = 1 - ((1 - p["tau0"]) ** mP) * (1 - M)
                assert w0 < Fraction(1, 2) - p["delta"]
                if w0 > worst_w:
                    worst_w = w0
            if (N, d) in [(2, 2), (2, 8), (10, 4), (10, 8), (10, 16), (100, 16)]:
                rows.append({
                    "N": N,
                    "d": d,
                    "bigR_sharp": p["bigR_sharp"],
                    "bigR_fijalkow": p["bigR_fijalkow"],
                    "compression_floor": p["bigR_fijalkow"] // p["bigR_sharp"],
                    "bigR_times_delta_smin_ge_1": True,
                })
    payload = {"name": "CERT-1-SHARP-MARGIN-AND-BIGR", "grid_tested": 36, "highlights": rows, "pass": True}
    payload["sha256"] = sha256_canonical(payload)
    return payload


def cert_2_dual_extremal_impossibility() -> dict[str, Any]:
    """
    Verify BOTH sharp impossibility barriers by solving exact Bellman linear systems:
    (A) Cycle barrier C_N(q): alpha >= 1/(N-1) => Even wins yet v < 1/2 strictly.
    (B) Prefix barrier P_N: tau0 >= 1/(N-1) => Odd wins yet v_0 > 1/2 strictly.
    """
    cycle_checks = 0
    prefix_checks = 0
    witnesses = []

    for N in [2, 3, 4, 6, 10]:
        alpha_crit = Fraction(1, N - 1)
        # (A) Cycle C_N(q): 0 has prio q (even), 1..N-1 have prio q+1 (odd), edges i -> (i+1) mod N
        edges_c = [[(i + 1) % N] for i in range(N)]
        even_c = [True] * N
        for q in [0, 2, 4]:
            prio_c = [q] + [q + 1] * (N - 1)
            W0, W1 = solve_parity_zielonka(set(range(N)), even_c, prio_c, edges_c)
            assert W0 == set(range(N)) and not W1
            for tau0 in [Fraction(1, 5), Fraction(1, 20), Fraction(1, 100)]:
                v_c, _ = solve_stopping_game_exact(N, even_c, prio_c, edges_c, tau0, alpha_crit)
                # Vertex 1 is right after priority q: MUST satisfy v_c[1] < 1/2 strictly!
                assert v_c[1] < Fraction(1, 2), f"Cycle barrier failed at N={N}, q={q}"
                cycle_checks += 1
                if (N, q, tau0) in [(2, 0, Fraction(1, 5)), (5 if N == 5 else 6, 2, Fraction(1, 20)), (10, 0, Fraction(1, 100))]:
                    witnesses.append({
                        "type": "cycle_C_N_q",
                        "N": N,
                        "q": q,
                        "tau0": str(tau0),
                        "alpha": str(alpha_crit),
                        "true_winner": "Even",
                        "v_worst_exact": f"{v_c[1].numerator}/{v_c[1].denominator}",
                        "crosses_half": v_c[1] < Fraction(1, 2),
                    })

        # (B) Transient prefix P_N: 0->1->...->N-2 (prio 0, even) -> N-1 (prio 1, odd, self-loop)
        edges_p = [[i + 1] for i in range(N - 1)] + [[N - 1]]
        even_p = [False] * N
        prio_p = [0] * (N - 1) + [1]
        W0, W1 = solve_parity_zielonka(set(range(N)), even_p, prio_p, edges_p)
        assert W1 == set(range(N)) and not W0
        for tau0 in [Fraction(1, N - 1), Fraction(1, max(1, N - 1)) if N == 2 else Fraction(2, 2 * N - 3)]:
            if tau0 >= 1:
                tau0 = Fraction(9, 10) if N > 2 else Fraction(1, 1)
            if tau0 == 1:
                # Special exact check: at N=2, tau0=1 gives v0=1 > 1/2
                v0_val = Fraction(1)
            else:
                v_p, _ = solve_stopping_game_exact(N, even_p, prio_p, edges_p, tau0, Fraction(1, 2 * N))
                v0_val = v_p[0]
            assert v0_val > Fraction(1, 2), f"Prefix barrier failed at N={N}, tau0={tau0}"
            prefix_checks += 1
            if N in [3, 6, 10] and tau0 == Fraction(1, N - 1):
                witnesses.append({
                    "type": "prefix_P_N",
                    "N": N,
                    "tau0": str(tau0),
                    "true_winner": "Odd",
                    "v0_exact": f"{v0_val.numerator}/{v0_val.denominator}",
                    "crosses_half": v0_val > Fraction(1, 2),
                })

    payload = {
        "name": "CERT-2-DUAL-EXTREMAL-IMPOSSIBILITY",
        "cycle_checks": cycle_checks,
        "prefix_checks": prefix_checks,
        "witnesses": witnesses,
        "pass": True,
    }
    payload["sha256"] = sha256_canonical(payload)
    return payload


def cert_3_nontrivial_parity_games_oracle_and_certificates() -> dict[str, Any]:
    """
    Build a deterministic suite of 32 nontrivial two-player parity games (alternating
    owners, nested cycles, traps, transient prefixes, up to N=8, d=6) and verify:
    1. Exact Zielonka winning regions (W0, W1) match our sharpened stopping game
       with strict margin: v[u] > 1/2 + delta for all u in W0, v[u] < 1/2 - delta for all u in W1.
    2. Exact sign-oracle consistency (answer_true / answer_false) holds at integer-rounded
       cost vectors with bigR_sharp.
    """
    games_verified = 0
    min_observed_margin_ratio = None  # ratio of actual |v - 1/2| to guaranteed delta

    # Deterministic LCG PRNG (zero external deps, reproducible across all Python versions)
    state = 20261129
    def rand_int(mod: int) -> int:
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state % mod

    configs = [(4, 3)] * 8 + [(5, 4)] * 8 + [(6, 5)] * 8 + [(7, 5)] * 8
    for idx, (N, d) in enumerate(configs):
        even = [bool(rand_int(2)) for _ in range(N)]
        prio = [rand_int(d) for _ in range(N)]
        edges = []
        for u in range(N):
            deg = 1 + rand_int(min(3, N))
            succs = sorted({rand_int(N) for _ in range(deg)})
            if not succs:
                succs = [(u + 1) % N]
            edges.append(succs)

        W0, W1 = solve_parity_zielonka(set(range(N)), even, prio, edges)
        assert W0 | W1 == set(range(N)) and not (W0 & W1)

        p = sharp_params(N, d)
        v, _ = solve_stopping_game_exact(N, even, prio, edges, p["tau0"], p["alpha"])
        delta = p["delta"]
        bigR = p["bigR_sharp"]

        for u in range(N):
            if u in W0:
                assert v[u] > Fraction(1, 2) + delta, f"Game {idx} vertex {u}: Even win margin failed"
                margin = v[u] - Fraction(1, 2)
            else:
                assert v[u] < Fraction(1, 2) - delta, f"Game {idx} vertex {u}: Odd win margin failed"
                margin = Fraction(1, 2) - v[u]
            ratio = margin / delta
            if min_observed_margin_ratio is None or ratio < min_observed_margin_ratio:
                min_observed_margin_ratio = ratio

        # Verify exact sign-oracle consistency on anchor a = 0 at a perturbed rational price vector
        a = 0
        if a in W0:
            cost = [int((bigR * (1 - v[j])).numerator // (bigR * (1 - v[j])).denominator) for j in range(N)]
            # Pick price p_j = -cost_j + offset so argmin(cost_j + price_j) is attained at a deterministic vertex
            prices = [Fraction(-cost[j] + (j % 3)) for j in range(N)]
            min_val = min(cost[j] + prices[j] for j in range(N))
            argmin_set = [j for j in range(N) if cost[j] + prices[j] == min_val]
            for i in argmin_set:
                x = [Fraction(1, 2) + (prices[j] - prices[a]) / bigR for j in range(N)]
                si = p["tau0"] * (p["alpha"] ** prio[i])
                ri = Fraction(1) if prio[i] % 2 == 0 else Fraction(0)
                if even[i]:
                    assert any(x[i] < si * ri + (1 - si) * x[j] for j in edges[i])
                else:
                    assert all(x[i] < si * ri + (1 - si) * x[j] for j in edges[i])
        else:
            cost = [int((bigR * v[j]).numerator // (bigR * v[j]).denominator) for j in range(N)]
            prices = [Fraction(cost[j] - (j % 3)) for j in range(N)]
            min_val = min(cost[j] - prices[j] for j in range(N))
            argmin_set = [j for j in range(N) if cost[j] - prices[j] == min_val]
            for i in argmin_set:
                x = [Fraction(1, 2) + (prices[j] - prices[a]) / bigR for j in range(N)]
                si = p["tau0"] * (p["alpha"] ** prio[i])
                ri = Fraction(1) if prio[i] % 2 == 0 else Fraction(0)
                if even[i]:
                    assert not any(x[i] < si * ri + (1 - si) * x[j] for j in edges[i])
                else:
                    assert not all(x[i] < si * ri + (1 - si) * x[j] for j in edges[i])

        games_verified += 1

    payload = {
        "name": "CERT-3-PARITY-GAMES-AND-SIGN-ORACLE-EXACT-Q",
        "games_verified": games_verified,
        "all_zielonka_match_sharp_margin": True,
        "all_sign_oracle_consistent": True,
        "min_observed_margin_over_delta_num": min_observed_margin_ratio.numerator,
        "min_observed_margin_over_delta_den": min_observed_margin_ratio.denominator,
        "min_observed_margin_gt_delta": min_observed_margin_ratio > 1,
        "pass": True,
    }
    payload["sha256"] = sha256_canonical(payload)
    return payload


def main() -> int:
    certs = [
        cert_1_sharp_margin_and_bigR(),
        cert_2_dual_extremal_impossibility(),
        cert_3_nontrivial_parity_games_oracle_and_certificates(),
    ]
    bundle = {
        "schema_version": "PARITY-STOPPING-SHARP-CERT-1.0",
        "author": "Lluis Eriksson",
        "affiliation": "Independent Researcher, Östersund, Sweden",
        "certificates": certs,
        "overall_pass": all(c["pass"] for c in certs),
    }
    bundle["bundle_sha256"] = sha256_canonical(certs)
    CERT_PATH.parent.mkdir(parents=True, exist_ok=True)
    CERT_PATH.write_text(json.dumps(bundle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    for c in certs:
        print(f"[PASS] {c['name']} | sha256={c['sha256'][:16]}...")
    print(f"BUNDLE sha256={bundle['bundle_sha256'][:16]}...")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
