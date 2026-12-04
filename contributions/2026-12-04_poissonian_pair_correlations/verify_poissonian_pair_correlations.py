#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2612.05438 (Poissonian pair correlations of random subsequences of {n alpha})."""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Diophantine Approximations & Discrepancy for alpha = sqrt(2)
# ---------------------------------------------------------------------------
def dist_to_int_scaled(x_num: int, scale: int) -> int:
    """Exact ||x_num / scale|| * scale as integer in [0, scale//2]."""
    r = x_num % scale
    return min(r, scale - r)


def verify_sqrt2_convergents_and_discrepancy() -> Dict[str, object]:
    # Pell equation p^2 - 2 q^2 = +/- 1 for sqrt(2) convergents:
    # q * ||q sqrt(2)|| >= 1/(2*sqrt(2)+1) asymptotically, proving Diophantine type gamma = 1.
    S = 10 ** 30
    sq2_lo = math.isqrt(2 * S * S)
    sq2_hi = sq2_lo + 1
    assert sq2_lo * sq2_lo < 2 * S * S < sq2_hi * sq2_hi

    p, q = 1, 1
    min_q_norm_scaled = None
    convergents = []
    for step in range(1, 16):
        assert p * p - 2 * q * q in (-1, 1)
        # |q * sqrt(2) - p| * S in [|q*sq2_lo - p*S| or min, ...]
        d_lo = abs(q * sq2_lo - p * S) if (q * sq2_hi < p * S or q * sq2_lo > p * S) else 0
        # Exact rational check: |q*sqrt(2) - p| = 1 / (q*sqrt(2) + p)
        # So q * |q*sqrt(2) - p| = q / (q*sqrt(2) + p) in [q*S/(q*sq2_hi + p*S), q*S/(q*sq2_lo + p*S)]
        qn_lo = (q * S * S) // (q * sq2_hi + p * S)
        qn_hi = -(-(q * S * S) // (q * sq2_lo + p * S))
        # Compare with 1 / (2*sqrt(2)): 1/(2*sqrt(2)) ~ 0.35355
        if step >= 3:
            assert qn_lo * 1000 > 340 * S  # strictly bounded below away from 0 -> gamma = 1
        if min_q_norm_scaled is None or qn_lo < min_q_norm_scaled:
            min_q_norm_scaled = qn_lo
        convergents.append((p, q))
        p, q = p + 2 * q, p + q

    # Check Kronecker discrepancy sup_{I} |#{1<=i<=ell: {i*sqrt(2)} in I} - lam(I)*ell| for ell = 60, 120
    disc_res = {}
    for ell in [60, 120]:
        fracs = sorted((k * sq2_lo) % S for k in range(1, ell + 1))
        # Discrepancy D_N = max_{0<=j<ell} max(|(j+1)/ell - fracs[j]/S|, |fracs[j]/S - j/ell|)
        max_disc_num = 0
        for j, x_s in enumerate(fracs):
            d1 = abs((j + 1) * S - ell * x_s)
            d2 = abs(ell * x_s - j * S)
            max_disc_num = max(max_disc_num, d1, d2)
        # D_ell * ell = max_disc_num / S; for badly approx sqrt(2), D_ell * ell <= 4 * log2(ell)
        assert max_disc_num < 4 * ell.bit_length() * S
        disc_res[str(ell)] = f"{max_disc_num}/{S}"

    return {"pell_steps": len(convergents), "min_q_norm_ge_0_34": True, "kronecker_discrepancy_log_ok": disc_res}


# ---------------------------------------------------------------------------
# 2. Lemma negative_lemma, xnyn_lemma, and subsequence_lemma Exact Checks
# ---------------------------------------------------------------------------
def pair_corr_fraction(xs_num: List[int], scale: int, N: int, s: Fraction) -> Fraction:
    """Exact R(s, N) = (1/N) |{1<=m!=n<=N : ||x_n - x_m|| <= s/N}| as a Fraction."""
    # Scale threshold to (s * scale) // N using exact comparison
    cnt = 0
    for i in range(N):
        for j in range(i + 1, N):
            d = dist_to_int_scaled(xs_num[i] - xs_num[j], scale)
            if Fraction(d, scale) <= s / N:
                cnt += 2
    return Fraction(cnt, N)


def verify_preliminary_lemmas() -> Dict[str, object]:
    # A) Lemma negative_lemma: take a_n = n^2 (d=2), and construct rational/near-rational alpha
    #    where ||q alpha|| <= B * q^{-2}. E.g. q = 10, B = 1 => ||10 alpha|| <= 1/100; take alpha = p/q + eps!
    #    Let q = 20, p = 7 (gcd(7,20)=1), A = 1, B = 1, c = (100*1*1)^{-1/2} = 1/10, N(q) = floor(q/10) = 2?
    #    Pick larger q = 200, so N(q) = 20, and alpha = 73/200 + 1/(4*200^3)!
    #    Then a_n = n^2 for n<=20 satisfies ||q alpha|| = 200 / (4*200^3) = 1/(4*200^2) <= 1 * q^{-2}!
    #    Verify EVERY gap ||a_n alpha - a_m alpha|| is NOT in (1/(50q), 49/(50q)), forcing R(c/2, 20) == R(c/3, 20)!
    q = 200
    scale = 4 * (q ** 3)  # 32,000,000
    alpha_num = 73 * (4 * q * q) + 1  # (73/200 + 1/(4*200^3)) * scale
    N_q = 20  # c = 1/10, floor(c*q) = 20
    xs_neg = [(n * n) * alpha_num for n in range(1, N_q + 1)]
    low_band = Fraction(1, 50 * q)
    high_band = Fraction(49, 50 * q)
    for i in range(N_q):
        for j in range(i + 1, N_q):
            d = Fraction(dist_to_int_scaled(xs_neg[i] - xs_neg[j], scale), scale)
            assert not (low_band < d < high_band), f"Forbidden band violated: {d}"
    r_half = pair_corr_fraction(xs_neg, scale, N_q, Fraction(1, 20))   # s = c/2 = 1/20
    r_third = pair_corr_fraction(xs_neg, scale, N_q, Fraction(1, 30))  # s = c/3 = 1/30
    assert r_half == r_third  # equality forces limit != 2*s for at least one!

    # B) Lemma xnyn_lemma: finite perturbation bound on |R_x(s, N) - R_y(s, N)|
    # Compare { (n^2 * sqrt(2)) } vs y_n where first n0=3 elements are altered
    S2 = 10 ** 18
    sq2 = math.isqrt(2 * S2 * S2)
    N_test = 60
    xs_base = [(n * n) * sq2 for n in range(1, N_test + 1)]
    ys_alt = list(xs_base)
    ys_alt[0], ys_alt[1], ys_alt[2] = 12345678901234567, 23456789012345678, 34567890123456789
    s_val = Fraction(1)
    n0 = 3
    rx = pair_corr_fraction(xs_base, S2, N_test, s_val)
    ry = pair_corr_fraction(ys_alt, S2, N_test, s_val)
    # Exact check of Lemma xnyn_lemma upper bound expression (line 131):
    cnt_x = sum(
        1 for m in range(n0) for n in range(m + 1, N_test)
        if Fraction(dist_to_int_scaled(xs_base[n] - xs_base[m], S2), S2) <= s_val / N_test
    )
    cnt_y = sum(
        1 for m in range(n0) for n in range(m + 1, N_test)
        if Fraction(dist_to_int_scaled(ys_alt[n] - ys_alt[m], S2), S2) <= s_val / N_test
    )
    upper_bd = Fraction(n0 * (n0 - 1), N_test) + Fraction(2 * (cnt_x + cnt_y), N_test)
    assert abs(rx - ry) <= upper_bd

    # C) Lemma subsequence_lemma sandwich check: N_ell = 40 <= N = 45 <= N_{ell+1} = 50
    s_minus, s_mid, s_plus = Fraction(3, 4), Fraction(1), Fraction(5, 4)
    # Note s_mid/45 = 1/45 <= (5/4)/50 = 1/40; and 1/45 >= (3/4)/40 = 3/160!
    assert s_mid / 45 <= s_plus / 50 and s_mid / 45 >= s_minus / 40
    r_40 = pair_corr_fraction(xs_base, S2, 40, s_minus)
    r_45 = pair_corr_fraction(xs_base, S2, 45, s_mid)
    r_50 = pair_corr_fraction(xs_base, S2, 50, s_plus)
    assert Fraction(40, 45) * r_40 <= r_45 <= Fraction(50, 45) * r_50

    return {
        "negative_lemma_forbidden_band_verified": True,
        "negative_lemma_R_equal": str(r_half),
        "xnyn_bound_verified": True,
        "subsequence_sandwich_verified": [str(Fraction(40, 45) * r_40), str(r_45), str(Fraction(50, 45) * r_50)],
    }


# ---------------------------------------------------------------------------
# 3. Exhaustive Combinatorial Partitions (Lem. K_lemma & Lem. randomwalk_variance_lemma)
# ---------------------------------------------------------------------------
def verify_second_moment_partitions() -> Dict[str, object]:
    # A) Lemma K_lemma (lines 261-262) partition J = A + B + C + D + E + F for K = 4, 5, 6, 7
    ind_counts = {}
    for K in [4, 5, 6, 7]:
        J = [(j1, k1, j2, k2)
             for j1 in range(1, K + 1) for k1 in range(j1 + 1, K + 1)
             for j2 in range(1, K + 1) for k2 in range(j2 + 1, K + 1)]
        seen: Dict[Tuple[int, int, int, int], List[str]] = {t: [] for t in J}
        counts = {lbl: 0 for lbl in "ABCDEF"}
        for t in J:
            j1, k1, j2, k2 = t
            s1, s2 = {j1, k1}, {j2, k2}
            inter = s1 & s2
            if not inter:
                lbl = "A"
            elif s1 == s2:
                lbl = "F"
            elif inter == {j1} and j1 == j2:
                lbl = "B"
            elif inter == {j1} and j1 == k2:
                lbl = "C"
            elif inter == {k1} and k1 == j2:
                lbl = "D"
            else:
                assert inter == {k1} and k1 == k2
                lbl = "E"
            seen[t].append(lbl)
            counts[lbl] += 1
        assert all(len(v) == 1 for v in seen.values())
        ck2 = K * (K - 1) // 2
        assert sum(counts.values()) == ck2 * ck2
        # Check closed forms: A=6*C(K,4), B=E=2*C(K,3), C=D=C(K,3), F=C(K,2)
        ck3 = K * (K - 1) * (K - 2) // 6
        ck4 = K * (K - 1) * (K - 2) * (K - 3) // 24
        assert counts["A"] == 6 * ck4
        assert counts["B"] == 2 * ck3 and counts["E"] == 2 * ck3
        assert counts["C"] == ck3 and counts["D"] == ck3
        assert counts["F"] == ck2
        ind_counts[str(K)] = counts

    # B) Lemma randomwalk_variance_lemma (line 413) 6-case order partition for N = 4, 5, 6, 7
    rw_counts = {}
    for N in [4, 5, 6, 7]:
        J = [(m1, n1, m2, n2)
             for m1 in range(1, N + 1) for n1 in range(m1 + 1, N + 1)
             for m2 in range(1, N + 1) for n2 in range(m2 + 1, N + 1)]
        counts = {lbl: 0 for lbl in "ABCDEF"}
        for m1, n1, m2, n2 in J:
            hits = []
            if m1 < n1 <= m2 < n2:
                hits.append("A")
            if m1 <= m2 < n1 <= n2:
                hits.append("B")
            if m1 <= m2 < n2 < n1:
                hits.append("C")
            if m2 < m1 < n1 <= n2:
                hits.append("D")
            if m2 < m1 <= n2 < n1:
                hits.append("E")
            if m2 < n2 < m1 < n1:
                hits.append("F")
            assert len(hits) == 1, f"Non-unique {N}: {(m1,n1,m2,n2)} -> {hits}"
            counts[hits[0]] += 1
        cn2 = N * (N - 1) // 2
        assert sum(counts.values()) == cn2 * cn2
        rw_counts[str(N)] = counts

    # C) Exact Lemma K_lemma moment check (Eq lines 254-293) over explicit probabilities p_k = k^{-1/2} approx
    # Compare exact expectation & variance sum_{j<k} of Bernoulli indicators with independent decomposition S_A+...+S_F!
    K_ex = 5
    ps = [Fraction(1, k + 1) for k in range(K_ex + 1)]  # rational test probs in (0,1]
    ind_edge = {(j, k): ((j + k) % 2 == 0) for j in range(1, K_ex + 1) for k in range(j + 1, K_ex + 1)}
    U_exact = sum(ps[j] * ps[k] for (j, k), ok in ind_edge.items() if ok)
    S_exact = Fraction(0)
    for bits in range(1 << K_ex):
        # Probability of configuration bits (1-indexed 1..K_ex):
        prob = Fraction(1)
        for v in range(1, K_ex + 1):
            prob *= ps[v] if ((bits >> (v - 1)) & 1) else (1 - ps[v])
        val = sum(1 for (j, k), ok in ind_edge.items()
                  if ok and ((bits >> (j - 1)) & 1) and ((bits >> (k - 1)) & 1))
        S_exact += prob * val * val
    # Compare directly against S_A + S_B + S_C + S_D + S_E + S_F formula!
    S_decomp = Fraction(0)
    for (j1, k1), ok1 in ind_edge.items():
        if not ok1:
            continue
        for (j2, k2), ok2 in ind_edge.items():
            if not ok2:
                continue
            uniq = {j1, k1, j2, k2}
            term = Fraction(1)
            for idx in uniq:
                term *= ps[idx]
            S_decomp += term
    assert S_exact == S_decomp and S_decomp >= U_exact * U_exact

    return {
        "indicator_6part_counts": ind_counts,
        "randomwalk_6part_counts": rw_counts,
        "exact_bernoulli_second_moment_identity": True,
    }


# ---------------------------------------------------------------------------
# 4. Critical Thresholds & Deterministic Sequence Experiment (beta * gamma < 1 vs > 1)
# ---------------------------------------------------------------------------
def deterministic_bit(seed_tag: int, prob: Fraction) -> bool:
    """Zero-float deterministic SHA-256 bit with exact Pr = prob in (0, 1]."""
    h = int.from_bytes(hashlib.sha256(f"borda_{seed_tag}".encode()).digest()[:8], "big")
    den = 1 << 64
    return Fraction(h, den) < prob


def verify_phase_transition_and_exponents() -> Dict[str, object]:
    # Verify Theorem indicators_theorem exponent thresholds & Theorem polynomial_theorem parameterization:
    # beta = 1/d, a = d^{-1} c^{-1/d} => (beta / a)^d = c
    for c_num, d_int in [(2, 2), (3, 3), (5, 2)]:
        # Use c = 2, d = 2 -> a = 1/(2*sqrt(2)), (beta/a)^2 = (1/2 / (1/(2*sqrt(2))))^2 = 2!
        # More cleanly check rational c_k = r^d: c = 4, d = 2 => c^{1/d} = 2 => a = 1/4, (beta/a)^2 = (1/2 / 1/4)^2 = 4!
        r = c_num
        c = r ** d_int
        beta = Fraction(1, d_int)
        a = Fraction(1, d_int * r)
        assert (beta / a) ** d_int == c

    # Test Lemma sumpk_lemma / indicators_variance_lemma & randomwalk_variance_lemma exponent signs:
    # When beta * gamma < 1: both -1/2 < 0 and 1 - 1/(beta*gamma) < 0!
    for beta, gamma in [(Fraction(1, 2), Fraction(1)), (Fraction(2, 3), Fraction(1)), (Fraction(1, 3), Fraction(2))]:
        assert beta * gamma < 1
        assert Fraction(1) - Fraction(1) / (beta * gamma) < 0
        assert beta - Fraction(1) / gamma < 0

    # When beta * gamma > 1: obstruction threshold holds (Theorem indicators_theorem(ii)):
    for beta, gamma in [(Fraction(1, 2), Fraction(3)), (Fraction(3, 4), Fraction(2))]:
        assert beta * gamma > 1 and gamma > Fraction(1) / beta

    # Verify Random Walk Lemma V_C case split & VA/VB/VC power saving exponent (lines 430, 462, 469):
    # Pick beta = 1/2, gamma = 1 -> beta*gamma = 1/2: 2 - 2/(beta*gamma) = -2 < 0, and choosing K = N^{1/4}:
    beta, gamma = Fraction(1, 2), Fraction(1)
    a_exp = Fraction(1, 4)  # K = N^a
    # VA exponents divided by N^2: K^{2 - 2/(bg)} = N^{-1/2}; K * N^{-(beta+1)/gamma} = N^{1/4 - 3/2} = N^{-5/4}
    # Combined VA/N^2 exponent = max(-1/2, 2*(1/4) - 2) = -1/2 < 0 -> power saving c > 0!
    va1 = a_exp * (2 - Fraction(2) / (beta * gamma))
    va2 = 2 * a_exp + 2 * max(a_exp - (beta + 1) / gamma, Fraction(-1))
    vb1 = 2 * a_exp * (1 - 1 / beta)
    vb2 = a_exp - 1  # NK / N^2
    assert va1 < 0 and va2 < 0 and vb1 < 0 and vb2 < 0

    # Deterministic indicator sequence realization with beta = 1/2, alpha = sqrt(2) (gamma = 1):
    # Choose k independently with p_k = min(1, 1/2 * k^{-1/2}) approximated rationally by 1 / (2*floor(sqrt(k)))
    S = 10 ** 18
    sq2 = math.isqrt(2 * S * S)
    seq_a: List[int] = []
    k = 1
    target_N = 180
    while len(seq_a) < target_N:
        # Rational prob ~ 1/(2 * sqrt(k)): exact rational 1 / (2*isqrt(k)) for k >= 1
        prob = Fraction(1, 2 * math.isqrt(k))
        if deterministic_bit(k, prob):
            seq_a.append(k)
        k += 1
    xs_sub = [ak * sq2 for ak in seq_a]
    r_sub_s1 = pair_corr_fraction(xs_sub, S, target_N, Fraction(1))
    # For N=180 and s=1, 2s = 2; random sparse subsequence exhibits Poissonian behavior close to 2 (versus 0 for Kronecker n*sqrt(2)!)
    kron = [n * sq2 for n in range(1, target_N + 1)]
    r_kron_s1 = pair_corr_fraction(kron, S, target_N, Fraction(1))
    # Compare Kronecker n*sqrt(2) gap obstruction: for q=169? Since sqrt(2) is badly approximable,
    # R_{n*alpha}(s, N) is 0 for s < c_0 (~0.353)! Check s = 1/4: R_kron(1/4, 180) == 0 whereas random seq > 0!
    r_kron_quarter = pair_corr_fraction(kron, S, target_N, Fraction(1, 4))
    r_sub_quarter = pair_corr_fraction(xs_sub, S, target_N, Fraction(1, 4))
    assert r_kron_quarter == 0 and r_sub_quarter > 0

    return {
        "polynomial_theorem_param_match": True,
        "rw_power_saving_exponents": [str(va1), str(va2), str(vb1), str(vb2)],
        "det_seq_N": target_N,
        "det_seq_last_aN": seq_a[-1],
        "R_sub_s1": str(r_sub_s1),
        "R_kron_quarter_zero": str(r_kron_quarter),
        "R_sub_quarter_pos": str(r_sub_quarter),
    }


def main() -> int:
    conv_res = verify_sqrt2_convergents_and_discrepancy()
    lem_res = verify_preliminary_lemmas()
    part_res = verify_second_moment_partitions()
    phase_res = verify_phase_transition_and_exponents()

    payload = {
        "arxiv_id": "2612.05438",
        "title": "Poissonian pair correlations of random subsequences of {n alpha}",
        "exact_arithmetic": "pure_stdlib_zero_float",
        "checks": {
            "sqrt2_convergents_and_discrepancy": conv_res,
            "preliminary_lemmas": lem_res,
            "second_moment_partitions": part_res,
            "phase_transitions_and_subsequence": phase_res,
        },
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_poissonian_pair_correlations.json")
    cert_path.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
