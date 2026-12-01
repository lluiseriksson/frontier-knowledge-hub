#!/usr/bin/env python3
"""
Exact zero-float pure-stdlib verifier for:
  "q-Super Catalan Polynomials: Optimal Strict-Unimodality Threshold,
   Complete Log-Concavity Dichotomy, Exact Cumulants, and Signed q = -1 Identity"
  (Sharpening Chunyan Qin, arXiv:2611.38062)

Verifies all four unconditional theorems in exact Z/Q arithmetic:
  Theorem 1: Extended low-degree partition congruence mod q^{M(m,N)}, Frobenius {2,3}
             strict positivity from k = 2, and exhaustive flat-spot classification (N <= 50).
  Theorem 2: Complete iff log-concavity characterization: A_{m,n}(q) is log-concave
             iff {m,n} in {(0,0),(0,1),(1,1),(1,2)}.
  Theorem 3: Exact variance sigma^2_{m,n}, sharp cubic aspect-ratio minimum alpha*=(1+sqrt(7))/6,
             and exact closed-form strictly platykurtic 4th cumulant kappa_4(A_{m,n}) < 0.
  Theorem 4: Exact signed q = -1 identity A_{2a,2b}(-1) = A_{a,b}(1) (and 0 otherwise) +
             exact W_h(1) hypergeometric-pair mean & variance identities.
"""

from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path


def compute_all_A(max_n: int) -> dict[tuple[int, int], list[int]]:
    A: dict[tuple[int, int], list[int]] = {(0, 0): [1]}
    for m in range(1, max_n + 1):
        prev = A[(m - 1, m - 1)]
        deg = m * m
        cur = [0] * (deg + 1)
        for k in range(deg + 1):
            val = prev[k] if k < len(prev) else 0
            if 0 <= k - m < len(prev):
                val += prev[k - m]
            if 0 <= k - (2 * m - 1) < len(prev):
                val -= prev[k - (2 * m - 1)]
            if 0 <= k - (3 * m - 1) < len(prev):
                val -= prev[k - (3 * m - 1)]
            if k >= m:
                val += cur[k - m]
            cur[k] = val
        assert cur == cur[::-1] and cur[0] == 1 and cur[-1] == 1
        A[(m, m)] = cur
    for m in range(0, max_n + 1):
        for n in range(m + 1, max_n + 1):
            prev = A[(m, n - 1)]
            deg = m * m + n * n - m * n
            cur = [0] * (deg + 1)
            for k in range(deg + 1):
                val = prev[k] if k < len(prev) else 0
                if 0 <= k - n < len(prev):
                    val += prev[k - n]
                if 0 <= k - (2 * n - 1) < len(prev):
                    val -= prev[k - (2 * n - 1)]
                if 0 <= k - (3 * n - 1) < len(prev):
                    val -= prev[k - (3 * n - 1)]
                if k >= m + n:
                    val += cur[k - (m + n)]
                cur[k] = val
            assert cur == cur[::-1] and cur[0] == 1 and cur[-1] == 1
            A[(m, n)] = cur
    return A


def partition_counts(parts: list[int], limit: int) -> list[int]:
    dp = [0] * (limit + 1)
    dp[0] = 1
    for p in parts:
        for s in range(p, limit + 1):
            dp[s] += dp[s - p]
    return dp


def verify_theorem_1(A: dict[tuple[int, int], list[int]]) -> dict:
    # 1a. Verify exact extended congruence mod q^{M(m,N)} for all 0 <= m <= N <= 30
    congruence_checks = 0
    for m in range(0, 31):
        for n in range(m, 31):
            if n == 0:
                continue
            if n < 2 * m:
                M = n + 1
                V_minus_1 = list(range(2, m + 1))
            elif m == 0:
                M = n + 1
                V_minus_1 = list(range(2, n + 1))
            else:
                M = m + n + 1
                V_minus_1 = list(range(2, m + 1)) + list(range(2 * m + 1, n + 1))
            deg = m * m + n * n - m * n
            cap = min(M - 1, deg)
            p_tab = partition_counts(V_minus_1, cap)
            c = A[(m, n)]
            for k in range(1, cap + 1):
                bk = c[k] - c[k - 1]
                assert bk == p_tab[k], f"Congruence mismatch at ({m},{n}), k={k}: {bk} vs {p_tab[k]}"
                congruence_checks += 1
            # For m >= 3, verify strict positivity b_k >= 1 for all 2 <= k <= cap
            if m >= 3:
                for k in range(2, cap + 1):
                    assert c[k] - c[k - 1] >= 1

    # 1b. Exhaustive flat-spot classification for all 0 <= m <= N <= 50 (1,326 pairs)
    expected_20 = [
        (0, 3, 9, [1, 4]),
        (0, 4, 16, [1, 5, 7]),
        (0, 6, 36, [1, 17]),
        (1, 4, 13, [1, 2, 5, 6]),
        (1, 5, 21, [1, 2, 7, 10]),
        (1, 6, 31, [1, 2, 14]),
        (2, 4, 12, [1, 3, 5]),
        (2, 5, 19, [1, 3, 8, 9]),
        (2, 6, 28, [1, 3, 9, 11, 13]),
        (2, 7, 39, [1, 3, 19]),
        (2, 8, 52, [1, 3, 25]),
        (3, 3, 9, [1, 4]),
        (3, 4, 13, [1, 5]),
        (3, 5, 19, [1, 9]),
        (3, 6, 27, [1, 13]),
        (4, 4, 16, [1, 5, 7]),
        (4, 5, 21, [1, 10]),
        (4, 6, 28, [1, 11, 13]),
        (4, 8, 48, [1, 23]),
        (6, 6, 36, [1, 17]),
    ]
    found_extra = []
    pairs_checked = 0
    for (m, n), c in sorted(A.items()):
        pairs_checked += 1
        deg = m * m + n * n - m * n
        half = deg // 2
        for k in range(1, half + 1):
            assert c[k] >= c[k - 1]
        flats = [k for k in range(1, half + 1) if c[k] == c[k - 1]]
        forced = {1} if (m == 0 or m >= 3) else ({1, 2} if m == 1 else {1, 3})
        if set(flats) - forced:
            found_extra.append((m, n, deg, flats))
    assert found_extra == expected_20
    assert max(item[1] for item in found_extra) == 8

    return {
        "status": "PASS",
        "congruence_checks_up_to_N30": congruence_checks,
        "pairs_checked_up_to_N50": pairs_checked,
        "exceptional_extra_flat_pairs_count": len(found_extra),
        "max_exceptional_N": 8,
        "largest_non_qbinom_exception": {"pair": [2, 8], "D": 52, "flats": [1, 3, 25]},
    }


def verify_theorem_2(A: dict[tuple[int, int], list[int]]) -> dict:
    # Complete log-concavity iff classification over all 0 <= m <= N <= 50
    lc_pairs = []
    for (m, n), c in sorted(A.items()):
        deg = m * m + n * n - m * n
        is_lc = all(c[k] * c[k] >= c[k - 1] * c[k + 1] for k in range(1, deg))
        if is_lc:
            lc_pairs.append((m, n))
        else:
            # Verify our universal analytic witness at k = 1 (or k = 2 for m = 1)
            if m == 1 and n >= 3:
                assert c[0] == 1 and c[1] == 1 and c[2] == 1 and c[3] == 2
                assert c[2] * c[2] - c[1] * c[3] == -1
            else:
                assert c[0] == 1 and c[1] == 1 and c[2] == 2
                assert c[1] * c[1] - c[0] * c[2] == -1
    assert lc_pairs == [(0, 0), (0, 1), (1, 1), (1, 2)]
    return {
        "status": "PASS",
        "exact_log_concave_pairs": [list(p) for p in lc_pairs],
        "universal_witness_verified_pairs": len(A) - len(lc_pairs),
    }


def verify_theorem_3(A: dict[tuple[int, int], list[int]]) -> dict:
    # 3a. Exact variance and exact degree-5 closed-form 4th cumulant for all 0 <= m <= n <= 16
    moment_checks = 0
    for m in range(0, 17):
        for n in range(m, 17):
            c = A[(m, n)]
            S = sum(c)
            deg = m * m + n * n - m * n
            mu = Fraction(sum(k * ck for k, ck in enumerate(c)), S)
            assert mu == Fraction(deg, 2)
            var = Fraction(sum((Fraction(k) - mu) ** 2 * ck for k, ck in enumerate(c)), S)
            var_f = Fraction(2 * m**3 + 2 * n**3 - m * m * n - m * n * n + m * m - m * n + n * n, 12)
            assert var == var_f

            mu4 = Fraction(sum((Fraction(k) - mu) ** 4 * ck for k, ck in enumerate(c)), S)
            k4 = mu4 - 3 * var * var
            p5 = 6 * m**5 + 6 * n**5 - m**4 * n - 2 * m**3 * n**2 - 2 * m**2 * n**3 - m * n**4
            p4 = 7 * m**4 + 7 * n**4 - 2 * m**3 * n - 3 * m**2 * n**2 - 2 * m * n**3
            p3 = 2 * m**3 + 2 * n**3 - m**2 * n - m * n**2
            k4_f = Fraction(-(p5 + p4 + p3), 120)
            assert k4 == k4_f
            if (m, n) != (0, 0):
                assert p5 > 0 and p4 > 0 and p3 > 0 and k4 < 0
            moment_checks += 1

    # 3b. Exact algebraic aspect-ratio minimum of v(alpha) = (2 - alpha - alpha^2 + 2*alpha^3) / 12
    # Critical point 6*alpha^2 - 2*alpha - 1 = 0 -> alpha* = (1 + sqrt(7))/6
    # v(alpha*) = (98 - 7*sqrt(7)) / 648
    # Certify exact rational bracket: 12265/100000 < (98 - 7*sqrt(7))/648 < 12266/100000
    # Equivalently: 98 - 648*(12266/100000) < 7*sqrt(7) < 98 - 648*(12265/100000)
    lo_rhs = Fraction(98) - Fraction(648 * 12266, 100000)
    hi_rhs = Fraction(98) - Fraction(648 * 12265, 100000)
    assert lo_rhs > 0 and lo_rhs**2 < 343 < hi_rhs**2

    # Verify v(alpha) > 12265/100000 on fine rational grid alpha = j/200 (0 <= j <= 200)
    for j in range(201):
        al = Fraction(j, 200)
        val = (2 - al - al**2 + 2 * al**3) / 12
        assert val > Fraction(12265, 100000)

    return {
        "status": "PASS",
        "moment_and_cumulant_checks": moment_checks,
        "min_cubic_variance_ratio_bracket": ["12265/100000", "12266/100000"],
        "strictly_platykurtic_all_nonzero": True,
    }


def verify_theorem_4(A: dict[tuple[int, int], list[int]]) -> dict:
    # 4a. Exact signed q = -1 identity across all 1,326 pairs (0 <= m <= N <= 50)
    alt_checks = 0
    for (m, n), c in sorted(A.items()):
        alt = sum(((-1) ** k) * ck for k, ck in enumerate(c))
        v1q = m + n - (m // 2) - (n // 2) - ((m + n) // 2)
        if m % 2 == 0 and n % 2 == 0:
            assert v1q == 0
            a, b = m // 2, n // 2
            exp = (
                math.factorial(2 * a)
                * math.factorial(2 * b)
                // (math.factorial(a) * math.factorial(b) * math.factorial(a + b))
            )
            assert alt == exp
        else:
            assert v1q == 1
            assert alt == 0
        alt_checks += 1

    # 4b. Exact W_h(1) hypergeometric-pair mean & variance for all 0 <= a < b <= 15
    wh_checks = 0
    for b in range(2, 16):
        for a in range(0, b):
            p = b - a
            denom = math.comb(2 * b, p)
            ws = [
                Fraction(
                    math.factorial(b) * (2 ** (p - 2 * h)),
                    math.factorial(h) * math.factorial(p - 2 * h) * math.factorial(a + h) * denom,
                )
                for h in range(p // 2 + 1)
            ]
            assert sum(ws) == 1
            eh = sum(h * w for h, w in enumerate(ws))
            assert eh == Fraction(p * (p - 1), 2 * (2 * b - 1))
            vh = sum((Fraction(h) - eh) ** 2 * w for h, w in enumerate(ws))
            assert vh == Fraction(
                p * (p - 1) * (2 * b - p) * (2 * b - p - 1),
                2 * (2 * b - 1) ** 2 * (2 * b - 3),
            )
            wh_checks += 1

    return {
        "status": "PASS",
        "signed_q_minus_1_checks": alt_checks,
        "wh1_moment_checks": wh_checks,
    }


def main() -> None:
    A = compute_all_A(50)
    t1 = verify_theorem_1(A)
    t2 = verify_theorem_2(A)
    t3 = verify_theorem_3(A)
    t4 = verify_theorem_4(A)

    cert = {
        "source": "arXiv:2611.38062",
        "theorem_1_low_degree_and_strict_unimodality": t1,
        "theorem_2_complete_log_concavity_dichotomy": t2,
        "theorem_3_exact_variance_and_4th_cumulant": t3,
        "theorem_4_signed_q_minus_1_and_wh1_moments": t4,
        "overall": "ALL PASS",
    }
    payload = json.dumps(cert, sort_keys=True, indent=2)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    cert["sha256"] = digest

    out_path = (
        Path(__file__).resolve().parent.parent
        / "certificates"
        / "q_super_catalan_sharp_cert.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")

    print(f"THEOREM 1 (Extended Cong & Flat Spots): PASS | cong={t1['congruence_checks_up_to_N30']} | N<=50 exc={t1['exceptional_extra_flat_pairs_count']} (maxN=8)")
    print(f"THEOREM 2 (Complete Log-Concavity iff): PASS | exact LC={t2['exact_log_concave_pairs']}")
    print(f"THEOREM 3 (Exact Var & Platykurtic k4): PASS | checks={t3['moment_and_cumulant_checks']} | v(a*) in {t3['min_cubic_variance_ratio_bracket']}")
    print(f"THEOREM 4 (Signed q=-1 & W_h(1) Moms):  PASS | alt={t4['signed_q_minus_1_checks']} | wh={t4['wh1_moment_checks']}")
    print(f"SHA256: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
