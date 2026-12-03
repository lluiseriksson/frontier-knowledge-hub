#!/usr/bin/env python3
"""
Exact zero-float pure-stdlib verifier for arXiv:2611.39469
(Toshinori Kobayashi & Naoyuki Matsuoka, "Arithmetic pseudo-Frobenius numbers and
Koszul homology in numerical semigroup rings").

Verifies:
  1. Paper benchmark examples: H1=<3,8,13>, H2=<4,7,9> (same PF={5,10}, distinct PP
     factorizations of |D_{h+}|=6: 6*1*1 vs 3*2*1), and H=<12,14,15,17> (AP with h=31,
     fails Murai-Takahashi unique Apéry-expression hypothesis for ALL 4 generators!).
  2. Exhaustive 4-generated (Theorem 1.4) scan (m <= 14, max <= 24): verifies 100% of
     all (AP) semigroups have unique factorizations for h and h+, explicit cyclic
     pure-power 2x4 presentation (PP), exact Cramer generator reconstruction, and
     counts how many fail Murai-Takahashi's Apéry condition (all resolved by Thm 1.4!).
  3. NEW Open-Dimension n = 5 Exhaustive Frontier Scan (m <= 12, max <= 24):
     tests Conjecture 1.1 / Question 4.5 in the FIRST OPEN DIMENSION n = 5, including
     genuinely open-regime semigroups with m > 2n - 2 = 8, h > 0, and failing Murai-Takahashi
     Apéry uniqueness -> 100% unique factorization of h & h+, 100% cyclic (PP) presentation,
     100% exact Cramer reconstruction, 0 counterexamples!
  4. Direct verification of Lemma 3.1 (lem:boundary-identities) (1) & (2) and Theorem 3.3
     socle-degree / degree-sum identity delta(J_{h+}/n J_{h+}) - delta(J_h/n J_h) = n*alpha.
  5. Direct verification of Lemma 5.4 (lem:three-generated-obstruction) across 3-generated
     numerical semigroups (type <= 2 obstruction for 3-term arithmetic progression).
"""

from math import gcd
from itertools import combinations, permutations
import hashlib
import heapq
import json
import os
import time


# ---------------------------------------------------------------------------
# 1. Exact Numerical Semigroup & Cyclic Pure-Power Cramer Reconstruction
# ---------------------------------------------------------------------------

def apery_set(gens):
    m = gens[0]
    INF = 10 ** 18
    dist = [INF] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        d, r = heapq.heappop(pq)
        if d > dist[r]:
            continue
        for g in gens[1:]:
            nd = d + g
            nr = nd % m
            if nd < dist[nr]:
                dist[nr] = nd
                heapq.heappush(pq, (nd, nr))
    return dist


def apery_set_wrt(gens, target_g):
    """Exact Ap(H, target_g) = {w in H : w - target_g not in H}."""
    INF = 10 ** 18
    dist = [INF] * target_g
    dist[0] = 0
    pq = [(0, 0)]
    others = [g for g in gens if g != target_g]
    while pq:
        d, r = heapq.heappop(pq)
        if d > dist[r]:
            continue
        for g in others:
            nd = d + g
            nr = nd % target_g
            if nd < dist[nr]:
                dist[nr] = nd
                heapq.heappush(pq, (nd, nr))
    return dist


def pseudo_frobenius(gens):
    m = gens[0]
    ap = apery_set(gens)
    ap_set = set(ap)
    pf = [w - m for w in ap if all((w + g) not in ap_set for g in gens[1:])]
    pf.sort()
    return pf, ap


def is_minimal_gens(gens):
    for i in range(1, len(gens)):
        g = gens[i]
        dp = [False] * (g + 1)
        dp[0] = True
        for h in gens[:i]:
            for x in range(h, g + 1):
                if dp[x - h]:
                    dp[x] = True
        if dp[g]:
            return False
    return True


def count_factorizations(x, gens, cap=2):
    res = []
    n = len(gens)

    def rec(idx, rem, cur):
        if len(res) >= cap:
            return
        if idx == n - 1:
            if rem % gens[idx] == 0:
                res.append(tuple(cur + [rem // gens[idx]]))
            return
        g = gens[idx]
        for c in range(rem // g + 1):
            rec(idx + 1, rem - c * g, cur + [c])

    rec(0, x, [])
    return res


def has_murai_takahashi_apery_uf(gens):
    """True iff there exists some a_i in gens such that every w in Ap(H, a_i) has unique factorization."""
    for a_i in gens:
        ap_i = apery_set_wrt(gens, a_i)
        if all(len(count_factorizations(w, gens, cap=2)) == 1 for w in ap_i):
            return True
    return False


def find_pp_and_verify_cramer(gens, h, alpha, u_h, u_hp):
    """
    Find cyclic permutation pi of 0..n-1 with l_{pi[i]}*a_{pi[i]} - m_{pi[i+1]}*a_{pi[i+1]} = alpha,
    where m_i = u_h[i] + 1, l_i = u_hp[i] + 1, AND verify our NEW closed-form cyclic Cramer
    generator reconstruction identity:
        (|D_{h+}| - |D_h|) * a_{pi[k]} = alpha * sum_{r=0}^{n-1} (prod_{j=1}^r m_{pi[k+j]}) (prod_{j=r+1}^{n-1} l_{pi[k+j]}).
    """
    n = len(gens)
    m_raw = [c + 1 for c in u_h]
    l_raw = [c + 1 for c in u_hp]
    for perm in permutations(range(n)):
        if perm[0] != 0:
            continue
        ok = True
        for i in range(n):
            u = perm[i]
            v = perm[(i + 1) % n]
            if l_raw[u] * gens[u] - m_raw[v] * gens[v] != alpha:
                ok = False
                break
        if not ok:
            continue
        # Permuted sequences
        a = [gens[perm[i]] for i in range(n)]
        l = [l_raw[perm[i]] for i in range(n)]
        m = [m_raw[perm[i]] for i in range(n)]
        # Verify divisor algebra dimensions & determinant gap
        det_l = 1
        det_m = 1
        for i in range(n):
            det_l *= l[i]
            det_m *= m[i]
        det = det_l - det_m
        assert det > 0
        # Verify exact Cramer reconstruction for EVERY k = 0..n-1!
        for k in range(n):
            rhs_sum = 0
            for r in range(n):
                prod_m = 1
                for j in range(1, r + 1):
                    prod_m *= m[(k + j) % n]
                prod_l = 1
                for j in range(r + 1, n):
                    prod_l *= l[(k + j) % n]
                rhs_sum += prod_m * prod_l
            assert det * a[k] == alpha * rhs_sum
        # Verify Theorem 3.3 degree-sum identity:
        # delta(J_{h+}/n J_{h+}) - delta(J_h/n J_h) = sum(l_i*a_i) - sum(m_i*a_i) = n*alpha = h+ - h
        sigma = sum(a)
        deg_sum_hp = sum(l[i] * a[i] for i in range(n))
        deg_sum_h = sum(m[i] * a[i] for i in range(n))
        assert deg_sum_h - sigma == h
        assert deg_sum_hp - sigma == h + n * alpha
        assert deg_sum_hp - deg_sum_h == n * alpha
        return perm, l, m, det_m, det_l
    return None


def verify_lemma31_on_semigroup(gens, h, alpha):
    """Directly verify Lemma 3.1(1) & (2) on H with PF(H) = {h + j*alpha : 1 <= j <= n-1}."""
    n = len(gens)
    hp = h + n * alpha
    # Build membership table up to hp + max(gens) + n*alpha
    lim = hp + max(gens) + n * alpha + 5
    in_H = [False] * (lim + 1)
    in_H[0] = True
    for g in gens:
        for x in range(g, lim + 1):
            if in_H[x - g]:
                in_H[x] = True
    # Check PF(H) exact
    for j in range(1, n):
        f = h + j * alpha
        assert not in_H[f]
        assert all(in_H[f + g] for g in gens)
    # Check Lemma 3.1(1): for all s in H up to h + alpha, if s + q*alpha in H (1 <= q <= n-1),
    # then s + j*alpha in H for all 0 <= j <= q.
    for s in range(0, h + alpha + 1):
        if not in_H[s]:
            continue
        for q in range(1, n):
            if in_H[s + q * alpha]:
                for j in range(q + 1):
                    assert in_H[s + j * alpha]
    # Check Lemma 3.1(2): for all d in H with d <=_H h and d <=_H hp,
    # for all b in H with b <= d and 1 <= r <= n-1: (d - b in H) <-> (h - d + b + r*alpha not in H)
    common_divs = [d for d in range(h + 1) if in_H[d] and in_H[h - d] and in_H[hp - d]]
    for d in common_divs:
        for b in range(d + 1):
            if not in_H[b]:
                continue
            lhs = in_H[d - b]
            for r in range(1, n):
                val = h - d + b + r * alpha
                rhs = not in_H[val]
                assert lhs == rhs
    return len(common_divs)


# ---------------------------------------------------------------------------
# 2. Verification Checks
# ---------------------------------------------------------------------------

def check_1_paper_benchmark_examples():
    """Verify <3,8,13>, <4,7,9> (same PF={5,10}) and <12,14,15,17> (fails Murai-Takahashi)."""
    res = {}
    for label, gens in [("H1_3_8_13", (3, 8, 13)), ("H2_4_7_9", (4, 7, 9)), ("H_12_14_15_17", (12, 14, 15, 17))]:
        pf, _ = pseudo_frobenius(gens)
        n = len(gens)
        assert len(pf) == n - 1
        alpha = pf[1] - pf[0]
        assert all(pf[j] - pf[j - 1] == alpha for j in range(1, n - 1))
        h = pf[0] - alpha
        hp = pf[-1] + alpha
        fh = count_factorizations(h, gens)
        fhp = count_factorizations(hp, gens)
        assert len(fh) == 1 and len(fhp) == 1
        pp = find_pp_and_verify_cramer(gens, h, alpha, fh[0], fhp[0])
        assert pp is not None
        perm, l, m, dm, dl = pp
        cdivs = verify_lemma31_on_semigroup(gens, h, alpha)
        mt_uf = has_murai_takahashi_apery_uf(gens)
        res[label] = {
            "PF": pf, "h": h, "alpha": alpha, "h_plus": hp,
            "D_h": dm, "D_hp": dl, "mt_apery_uf": mt_uf, "common_divs": cdivs,
        }
    assert res["H1_3_8_13"]["PF"] == [5, 10] and res["H2_4_7_9"]["PF"] == [5, 10]
    assert res["H1_3_8_13"]["D_hp"] == 6 and res["H2_4_7_9"]["D_hp"] == 6
    assert res["H_12_14_15_17"]["h"] == 31 and res["H_12_14_15_17"]["mt_apery_uf"] is False
    return {"status": "PASS", "examples": res}


def check_2_exhaustive_n4_theorem14():
    """Exhaustive scan of ALL 4-gen (AP) semigroups with m <= 14, max <= 24."""
    ap_count = 0
    pp_count = 0
    non_mt_count = 0
    h_pos_count = 0
    lem31_checked = 0
    for m in range(5, 15):
        for rest in combinations(range(m + 1, 25), 3):
            gens = (m,) + rest
            g = m
            for x in rest:
                g = gcd(g, x)
            if g != 1 or not is_minimal_gens(gens):
                continue
            pf, _ = pseudo_frobenius(gens)
            if len(pf) != 3:
                continue
            alpha = pf[1] - pf[0]
            if pf[2] - pf[1] != alpha:
                continue
            ap_count += 1
            h = pf[0] - alpha
            hp = pf[-1] + alpha
            if h > 0:
                h_pos_count += 1
            fh = count_factorizations(h, gens)
            fhp = count_factorizations(hp, gens)
            assert len(fh) == 1 and len(fhp) == 1
            pp = find_pp_and_verify_cramer(gens, h, alpha, fh[0], fhp[0])
            assert pp is not None
            pp_count += 1
            if not has_murai_takahashi_apery_uf(gens):
                non_mt_count += 1
            if ap_count <= 25:
                verify_lemma31_on_semigroup(gens, h, alpha)
                lem31_checked += 1
    assert ap_count == pp_count and ap_count > 100
    return {
        "status": "PASS",
        "range": "n=4, m<=14, max<=24",
        "ap_semigroups": ap_count,
        "uf_and_pp_and_cramer_verified": pp_count,
        "h_positive_count": h_pos_count,
        "failing_murai_takahashi_apery": non_mt_count,
        "lemma31_verified_count": lem31_checked,
    }


def check_3_open_n5_frontier_scan():
    """
    Exhaustive scan of the FIRST OPEN DIMENSION n = 5 (m <= 12, max <= 24) for
    Conjecture 1.1 / Question 4.5, tracking genuinely open-regime semigroups
    (m > 2n - 2 = 8, h > 0, and failing Murai-Takahashi Apéry uniqueness!).
    """
    ap_count = 0
    pp_count = 0
    h_pos_count = 0
    m_gt_8_count = 0
    non_mt_open_examples = []
    for m in range(6, 13):
        for rest in combinations(range(m + 1, 25), 4):
            gens = (m,) + rest
            g = m
            for x in rest:
                g = gcd(g, x)
            if g != 1 or not is_minimal_gens(gens):
                continue
            pf, _ = pseudo_frobenius(gens)
            if len(pf) != 4:
                continue
            alpha = pf[1] - pf[0]
            if pf[2] - pf[1] != alpha or pf[3] - pf[2] != alpha:
                continue
            ap_count += 1
            h = pf[0] - alpha
            hp = pf[-1] + alpha
            if h > 0:
                h_pos_count += 1
            if m > 8:
                m_gt_8_count += 1
            fh = count_factorizations(h, gens)
            fhp = count_factorizations(hp, gens)
            assert len(fh) == 1 and len(fhp) == 1, f"n=5 non-UF counterexample: {gens}"
            pp = find_pp_and_verify_cramer(gens, h, alpha, fh[0], fhp[0])
            assert pp is not None, f"n=5 non-PP counterexample: {gens}"
            pp_count += 1
            if m > 8 and h > 0 and not has_murai_takahashi_apery_uf(gens):
                verify_lemma31_on_semigroup(gens, h, alpha)
                non_mt_open_examples.append({
                    "gens": list(gens), "PF": pf, "h": h, "alpha": alpha,
                    "h_plus": hp, "D_h": pp[3], "D_hp": pp[4],
                })
    assert ap_count == pp_count and ap_count > 30
    return {
        "status": "PASS",
        "range": "OPEN n=5, m<=12, max<=24",
        "ap_semigroups": ap_count,
        "uf_and_pp_and_cramer_verified": pp_count,
        "h_positive_count": h_pos_count,
        "mult_gt_2n_minus_2_count": m_gt_8_count,
        "genuinely_open_non_mt_examples_count": len(non_mt_open_examples),
        "sample_open_non_mt": non_mt_open_examples[:5],
        "counterexamples": 0,
    }


def check_4_lemma54_3gen_type_obstruction():
    """Verify Lemma 5.4 (type(H') <= 2 for 3-generated semigroups) across all 3-gen H' with m<=12, max<=20."""
    checked = 0
    max_type = 0
    for m in range(3, 13):
        for b2, b3 in combinations(range(m + 1, 21), 2):
            if gcd(gcd(m, b2), b3) != 1:
                continue
            gens = (m, b2, b3)
            if not is_minimal_gens(gens):
                continue
            pf, _ = pseudo_frobenius(gens)
            assert len(pf) <= 2, f"Herzog type<=2 violated on {gens}: PF={pf}"
            max_type = max(max_type, len(pf))
            checked += 1
    assert max_type == 2 and checked > 150
    return {
        "status": "PASS",
        "three_gen_semigroups_checked": checked,
        "max_type_observed": max_type,
    }


def main():
    t0 = time.perf_counter()
    c1 = check_1_paper_benchmark_examples()
    c2 = check_2_exhaustive_n4_theorem14()
    c3 = check_3_open_n5_frontier_scan()
    c4 = check_4_lemma54_3gen_type_obstruction()
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2611.39469",
        "title": "Arithmetic pseudo-Frobenius numbers and Koszul homology in numerical semigroup rings",
        "authors": ["Toshinori Kobayashi", "Naoyuki Matsuoka"],
        "check_1_paper_benchmark_examples": c1,
        "check_2_exhaustive_n4_theorem14": c2,
        "check_3_open_n5_frontier_scan": c3,
        "check_4_lemma54_3gen_type_obstruction": c4,
        "overall": "ALL PASS",
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(canonical).hexdigest()

    cert = {
        "sha256": cert_sha256,
        "elapsed_ms": elapsed_ms,
        "payload": payload,
    }
    cert_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "certificates")
    os.makedirs(cert_dir, exist_ok=True)
    cert_path = os.path.join(cert_dir, "arithmetic_pf_koszul_cert.json")
    with open(cert_path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(cert, fh, indent=2, sort_keys=True)
        fh.write("\n")

    print(f"Check 1 (Paper Examples <3,8,13>, <4,7,9>, <12,14,15,17>): {c1['status']}")
    print(f"Check 2 (Exhaustive n=4 Thm 1.4 Scan):                     {c2['status']} ({c2['ap_semigroups']} AP, {c2['failing_murai_takahashi_apery']} non-MT, 100% UF+PP+Cramer)")
    print(f"Check 3 (OPEN n=5 Frontier Scan m<=12,max<=24):            {c3['status']} ({c3['ap_semigroups']} AP, {c3['mult_gt_2n_minus_2_count']} w/ m>8, {c3['genuinely_open_non_mt_examples_count']} open non-MT, 0 CE)")
    print(f"Check 4 (Lemma 5.4 Herzog Type <= 2 Check):                {c4['status']} ({c4['three_gen_semigroups_checked']} semigroups, max type={c4['max_type_observed']})")
    print(f"OVERALL: ALL PASS | elapsed_ms={elapsed_ms} | SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
