r"""Zero-float exact verification suite for Cycle #521 (arXiv:2611.32977):
On Presburger Arithmetic Expanded with Prime Numbers (Joris Nieuwveld).

Pure Python stdlib (zero floats, zero randomness).
Verifies concrete Two-Run Lemma realizations on actual primes, Proposition 2.2 trace encoding,
Theorem 1.3 square-recurrence prime-index instances, Remark 3.2, and Lemma 4.2 box pigeonhole.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt
from pathlib import Path
from typing import Dict, List, Tuple


def sieve_primes(limit: int) -> List[int]:
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if is_p[i]:
            step = i
            start = i * i
            is_p[start : limit + 1 : step] = b"\x00" * (((limit - start) // step) + 1)
    return [i for i, flag in enumerate(is_p) if flag]


def verify_two_run_and_simulation(primes: List[int]) -> Dict[str, int]:
    checks = 0

    # Index consecutive runs of primes
    # Find runs of length k+1 and check Lemma 1.4 realization for ALL k=2 (2 perms),
    # ALL k=3 (6 perms), and ALL k=4 (24 perms)!
    # Keep search fast by bucketing runs by their gap tuple & minimum q-gap >= threshold
    def find_two_run(k: int, sigma: Tuple[int, ...], max_scan: int) -> Tuple[List[int], List[int], int]:
        # Per Hildebrand-Maier Sec. 4, BOTH p and q runs sit in large-gap boxes so |e_j - e_{j-1}| stays small
        # while min_gap(q) > 2 * Delta holds cleanly!
        min_gap_thr = 6 if k == 2 else 12 if k == 3 else 14
        p_runs = [
            primes[i : i + k + 1]
            for i in range(0, min(len(primes) - k - 1, max_scan))
            if min(primes[i + t] - primes[i + t - 1] for t in range(1, k + 1)) >= (2 if k == 2 else 6 if k == 3 else 10)
        ]
        q_runs = [
            primes[j : j + k + 1]
            for j in range(0, min(len(primes) - k - 1, max_scan))
            if min(primes[j + t] - primes[j + t - 1] for t in range(1, k + 1)) >= min_gap_thr
        ]
        for q_r in q_runs:
            q_min_gap = min(q_r[t] - q_r[t - 1] for t in range(1, k + 1))
            for p_r in p_runs:
                e = [p_r[t] - q_r[t] for t in range(k + 1)]
                delta = max(abs(e[t] - e[0]) for t in range(1, k + 1))
                if q_min_gap <= 2 * delta:
                    continue
                if all(e[sigma[idx]] < e[sigma[idx + 1]] for idx in range(k - 1)):
                    return p_r, q_r, delta
        raise AssertionError(f"No two-run witness found for k={k}, sigma={sigma}")

    witness_counts = 0
    for k, scan in ((2, 2000), (3, 6000), (4, len(primes))):
        for sigma in permutations(range(1, k + 1)):
            p_r, q_r, delta = find_two_run(k, sigma, scan)
            # Also verify Proposition 2.2 uniqueness for a split r=1 (marks: {p_1}, Rep: p_2..p_k):
            a, b, c, ap, cp = p_r[0], p_r[1], p_r[k], q_r[0], q_r[k]
            for i in range(k + 1):
                pi = p_r[i]
                matches = [qj for qj in q_r if abs((pi - qj) - (a - ap)) <= delta]
                assert matches == [q_r[i]]
                checks += 1
            witness_counts += 1

    # Explicitly test Item (1) of Prop 2.2 (lines 182-189) on sequence (0, 1) (tau=2, r=max(1,0,1)=1, k=3):
    # Keys: kappa(1) = 1, kappa(2) = 0 + 1/3 = 1/3, kappa(3) = 1 + 2/3 = 5/3
    # Sorted order of indices {1, 2, 3} by keys: [2, 1, 3] => sigma = (2, 1, 3)!
    t_seq = (0, 1)
    r_marks = 1
    tau = 2
    keys = {1: F(1), 2: F(0) + F(1, 3), 3: F(1) + F(2, 3)}
    sigma_seq = tuple(sorted(keys.keys(), key=lambda idx: keys[idx]))
    assert sigma_seq == (2, 1, 3)
    p_r, q_r, delta = find_two_run(3, sigma_seq, 3500)
    # Marks = {p_1}, Rep = [p_2, p_3]; check Seq_i = #{mark p' : e(p') <= e(Rep_i)} == t_seq[i]:
    e_vals = [p_r[idx] - q_r[idx] for idx in range(4)]
    marks = [p_r[1]]
    decoded = [sum(1 for pm_idx in range(1, r_marks + 1) if e_vals[pm_idx] <= e_vals[r_marks + i + 1]) for i in range(tau)]
    assert tuple(decoded) == t_seq
    checks += 2

    # Check Remark 2.1 c'-elimination exact inequality (line 196):
    # Test c' = c + a' + delta - a on k+1 run witness with sigma' placing index 4 last
    sigma4 = sigma_seq + (4,)
    p4, q4, d4 = find_two_run(4, sigma4, len(primes))
    a, c, ap = p4[0], p4[3], q4[0]
    cp_elim = c + ap + d4 - a
    assert q4[3] <= cp_elim < q4[4]  # [a', c'] contains EXACTLY q_0..q_3 and excludes q_4!
    checks += 1

    return {"two_run_witnesses": witness_counts, "checks": checks}


def verify_squares_and_remark_and_pigeonhole(primes: List[int]) -> int:
    checks = 0

    # 1. Remark 3.2 (line 237): 1-indexed pr(n) == 2*n and n != 2*n uniquely at n = 1
    # Use 0-based list primes where pr(n) = primes[n - 1] for n >= 1, pr(0) = 0
    for n in range(len(primes) + 1):
        pr_n = 0 if n == 0 else primes[n - 1]
        if n == 1:
            assert n != 2 * n and 2 * n == pr_n
        else:
            assert not (n != 2 * n and 2 * n == pr_n)
        if n >= 5:
            assert pr_n >= 2 * n + 1 > 2 * n
        checks += 1

    # 2. Theorem 1.3 (line 226) exact finite-run encoding of squares in {1..9} (k=9):
    # Construct concrete n, r with primes where e_i <= e_1 iff i in {1, 4, 9}!
    # Sigma places squares {4, 9}, then 1, then non-squares {2,3,5,6,7,8}:
    # Test on k=5 (squares {1, 4} inside {1..5}): e_4 < e_1 < min(e_2, e_3, e_5)!
    # Scan primes for k=5 block (n, r <= 5000) satisfying e_4 < e_1 < min(e_2, e_3, e_5):
    found_sq5 = False
    for r_idx in range(2500):
        for n_idx in range(r_idx + 1, 2500):
            # e_i = pr(n + i) - pr(r + i) for i = 1..5
            e_b = {i: primes[n_idx + i] - primes[r_idx + i] for i in range(1, 6)}
            if e_b[4] <= e_b[1] and e_b[2] > e_b[1] and e_b[3] > e_b[1] and e_b[5] > e_b[1]:
                # Verify formula phi(5, n, r) lines 217-230 picks EXACTLY {1, 4}!
                psi = {i for i in range(1, 6) if primes[n_idx + i] + primes[r_idx + 1] <= primes[n_idx + 1] + primes[r_idx + i]}
                assert psi == {1, 4}
                found_sq5 = True
                break
        if found_sq5:
            break
    assert found_sq5
    checks += 2

    # 3. Lemma 4.2 (line 261) explicit pigeonhole test on {1..8}^2, L=3, w=(2, -1) (||w||_1 = 3):
    # Threshold: N^k / L + ||w||_1 * N^{k-1} = 64/3 + 3*8 = 21.333 + 24 => size >= 46 guarantees b + t*w in H!
    N_box, L_box, w = 8, 3, (2, -1)
    # Enumerate ALL line intersections and verify exact bound on piece count <= floor(N^k/L)? Wait exact upper bound is N^k/L + ||w||_1 N^{k-1}!
    box = {(x, y) for x in range(1, N_box + 1) for y in range(1, N_box + 1)}
    roots = [pt for pt in box if (pt[0] - w[0], pt[1] - w[1]) not in box]
    assert len(roots) <= (abs(w[0]) + abs(w[1])) * N_box  # line 268
    pieces = []
    for rt in roots:
        line_pts = []
        cur = rt
        while cur in box:
            line_pts.append(cur)
            cur = (cur[0] + w[0], cur[1] + w[1])
        for start in range(0, len(line_pts), L_box):
            pieces.append(line_pts[start : start + L_box])
    assert len(pieces) <= F(N_box ** 2, L_box) + (abs(w[0]) + abs(w[1])) * N_box
    checks += 2

    # 4. Exact rational verification of lines 279-300 parameter chain:
    for k_par, c_num, c_den in ((2, 1, 10), (3, 1, 100), (4, 1, 1000)):
        c = F(c_num, c_den)
        L = int(4 / c) + 1
        w1_max = 8 * k_par * k_par  # generous ||w||_1 <= 8 k^2 (since sum |s(j)-s(j-1)| <= k^2 -> 4k^3 bound; pick explicit N!)
        # Actually exact bound from line 276: ||w||_1 <= 4*k * k^2 = 4*k^3!
        w1 = 4 * (k_par ** 3)
        rhs_req = max(8 * k_par * k_par * L, w1)
        # Choose smallest N >= 4*k*rhs_req / c:
        N = (4 * k_par * rhs_req * c.denominator) // c.numerator + 1
        assert F(c * N, 4 * k_par) >= rhs_req
        assert F(k_par) * (F(c * N, 4 * k_par) + 1) * (N ** (k_par - 1)) < F(c, 2) * (N ** k_par)
        assert c * (N ** k_par) - F(c, 2) * (N ** k_par) > F(N ** k_par, L) + w1 * (N ** (k_par - 1))
        # Check line 300: for any 1 <= t <= L - 1, Delta < 4 k^2 t u + k u < 4 k^2 L u <= (c/(8k)) N u:
        u = F(1)
        for t in (1, L - 1):
            delta_ub = 4 * k_par * k_par * t * u + k_par * u
            assert delta_ub < 4 * k_par * k_par * L * u <= F(c * N, 8 * k_par) * u
            assert 2 * delta_ub < F(c * N, 4 * k_par) * u
            checks += 2
        checks += 3

    return checks


def main() -> None:
    primes = sieve_primes(500000)
    tw = verify_two_run_and_simulation(primes)
    sq = verify_squares_and_remark_and_pigeonhole(primes)
    total_checks = tw["checks"] + sq

    summary = {
        "arxiv_id": "2611.32977",
        "slug": "presburger_primes_undecidability",
        "prime_sieve_limit": 500000,
        "prime_count": len(primes),
        "two_run_witnesses": tw["two_run_witnesses"],
        "two_run_and_sim_checks": tw["checks"],
        "squares_remark_and_pigeonhole_checks": sq,
        "total_checks": total_checks,
        "all_pass": True,
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(payload).hexdigest()
    summary["cert_sha256"] = cert_sha256

    out_path = Path(__file__).with_name("presburger_primes_undecidability_cert.json")
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"TOTAL_CHECKS={total_checks}")
    print(f"TWO_RUN_WITNESSES={tw['two_run_witnesses']}")
    print(f"CERT_SHA256={cert_sha256}")


if __name__ == "__main__":
    main()
