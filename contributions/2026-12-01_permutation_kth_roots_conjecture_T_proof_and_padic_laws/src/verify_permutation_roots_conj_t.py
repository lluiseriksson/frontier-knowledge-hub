#!/usr/bin/env python3
"""
Exact zero-float integer/rational verification suite for:
  Lluis Eriksson (2026), "Complete Unconditional Proof of Conjecture 1.4 (T_k(c)=0 => c(c-1)|k),
  Exact p-adic Artin-Hasse Valuation Laws, {2,3,5}-Smooth Zero Classification, and Universal
  Non-Monotonicity of p^A_m(n)" (targeting arXiv:2611.38356, Luis Manuel Rivera).

Pure Python standard library only. ZERO floating-point arithmetic.
Run with: python -W error verify_permutation_roots_conj_t.py
"""

import hashlib
import json
import math
import pathlib
from fractions import Fraction


def vp_int(n: int, p: int) -> int:
    assert n != 0, "vp_int called on 0"
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vp_frac(q: Fraction, p: int) -> int:
    assert q != 0, "vp_frac called on 0"
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)


def T_and_R_tables(k: int, N: int):
    """Exact integer recurrence for T_k(c) and r_k(c) for 0 <= c <= N."""
    T = [0] * (N + 1)
    R = [0] * (N + 1)
    T[0] = 1
    R[0] = 1
    divs = [g for g in range(1, N + 1) if k % g == 0]
    div_set = set(divs)
    for c in range(1, N + 1):
        sT = 0
        sR = 0
        fall = 1  # (c-1)! / (c-g)!
        for g in range(1, c + 1):
            if g > 1:
                fall *= (c - g + 1)
            if g in div_set:
                termR = fall * R[c - g]
                sR += termR
                termT = fall * T[c - g]
                sT += termT if (g & 1) else -termT
        T[c] = sT
        R[c] = sR
    return T, R


def poly_mul(A, B, N):
    C = [Fraction(0)] * (N + 1)
    for i, a in enumerate(A):
        if a == 0:
            continue
        lim = min(len(B), N + 1 - i)
        for j in range(lim):
            b = B[j]
            if b != 0:
                C[i + j] += a * b
    return C


def poly_exp(P, N):
    """Exact formal exp(P) mod t^{N+1} where P[0] == 0."""
    assert P[0] == 0
    # Use differential equation E' = P' * E -> n * E[n] = sum_{j=1}^n j * P[j] * E[n-j]
    E = [Fraction(0)] * (N + 1)
    E[0] = Fraction(1)
    for n in range(1, N + 1):
        acc = Fraction(0)
        for j in range(1, min(n, len(P) - 1) + 1):
            if P[j] != 0:
                acc += j * P[j] * E[n - j]
        E[n] = acc / n
    return E


def verify_artin_hasse_factorization():
    """
    Verify directly in Q[t]/(t^{N+1}):
      1. E_p(u) = exp(sum_{j>=0} u^{p^j}/p^j) has all coefficients in Z_{(p)} (denominators coprime to p).
      2. For odd p and k = p^v m (p nmid m): E_k(t) = A_p(t) * A_p(t^{p^{v+1}})^{-1/p^{v+1}}
         with A_p(t) in 1 + t + t^2 Z_{(p)}[[t]].
      3. For p = 2 and even k = 2^v m (v>=1, m odd): E_k(t) = (H_2(t)/H_2(t^2)) * H_2(t^{2^{v+1}})^{+1/2^{v+1}}
         with H_2(t), H_2(t)/H_2(t^2) in 1 + t + t^2 Z_{(2)}[[t]].
    """
    N = 28
    # 1. Artin-Hasse integrality check for p in {2, 3, 5, 7}
    ah_checked = 0
    for p in (2, 3, 5, 7):
        P = [Fraction(0)] * (N + 1)
        pj = 1
        while pj <= N:
            P[pj] = Fraction(1, pj)
            pj *= p
        Ep = poly_exp(P, N)
        assert Ep[0] == 1 and Ep[1] == 1
        for n in range(N + 1):
            assert Ep[n].denominator % p != 0, f"Artin-Hasse failed p={p}, n={n}: {Ep[n]}"
            ah_checked += 1

    # 2. Exact identity check for representative (p, k) pairs
    id_checked = 0
    cases = [(2, 2), (2, 4), (2, 6), (2, 12), (3, 2), (3, 6), (3, 12), (3, 18), (5, 6), (5, 10)]
    for p, k in cases:
        v = vp_int(k, p)
        m = k // (p ** v)
        q = p ** (v + 1)
        # Direct E_k(t)
        logEk = [Fraction(0)] * (N + 1)
        for d in range(1, N + 1):
            if k % d == 0:
                logEk[d] = Fraction(1 if (d & 1) else -1, d)
        Ek = poly_exp(logEk, N)
        # Factorized form
        if p == 2:
            # H_2(t) = exp(sum_{e|m} (1/e) sum_{j>=0} t^{e 2^j}/2^j)
            logH = [Fraction(0)] * (N + 1)
            for e in range(1, m + 1):
                if m % e != 0:
                    continue
                pj = 1
                while e * pj <= N:
                    logH[e * pj] += Fraction(1, e * pj)
                    pj *= 2
            H2 = poly_exp(logH, N)
            for n in range(N + 1):
                assert H2[n].denominator % 2 != 0
            # log(H2(t) / H2(t^2)) + (1/q) log H2(t^q)
            logA = [Fraction(0)] * (N + 1)
            for n in range(1, N + 1):
                logA[n] += logH[n]
                if 2 * n <= N:
                    logA[2 * n] -= logH[n]
            A2 = poly_exp(logA, N)
            assert A2[0] == 1 and A2[1] == 1
            for n in range(N + 1):
                assert A2[n].denominator % 2 != 0
            logB = [Fraction(0)] * (N + 1)
            for n in range(1, N // q + 1):
                logB[n * q] = logH[n] / q
            B2 = poly_exp(logB, N)
            prod = poly_mul(A2, B2, N)
        else:
            logA = [Fraction(0)] * (N + 1)
            for e in range(1, m + 1):
                if m % e != 0:
                    continue
                sgn = 1 if (e & 1) else -1
                pj = 1
                while e * pj <= N:
                    logA[e * pj] += Fraction(sgn, e * pj)
                    pj *= p
            Ap = poly_exp(logA, N)
            assert Ap[0] == 1 and Ap[1] == 1
            for n in range(N + 1):
                assert Ap[n].denominator % p != 0
            logB = [Fraction(0)] * (N + 1)
            for n in range(1, N // q + 1):
                logB[n * q] = -logA[n] / q
            Bp = poly_exp(logB, N)
            prod = poly_mul(Ap, Bp, N)
        assert prod == Ek, f"Factorization mismatch at p={p}, k={k}"
        id_checked += 1
    return {"ah_coeff_checks": ah_checked, "factorization_checks": id_checked}


def verify_exact_valuation_and_parity_split():
    """
    Verify Theorems 1 & 2 across all primes p in {2, 3, 5, 7}, all even k <= 120,
    and all c = M * p^{v+1} + r <= 60 (M >= 1, r in {0, 1}):
      - Exact valuation: vp(T_k(c)) == vp(r_k(c)) == M * ((p^{v+1}-1)/(p-1) - (v+1))
      - Sharp parity split:
          p odd: vp(e_k(c)) == M*slope and vp(o_k(c)) >= M*slope + v + 1 + vp(M)
          p = 2, M even: vp(e_k(c)) == M*slope and vp(o_k(c)) >= M*slope + v + vp(M)
          p = 2, M odd:  vp(o_k(c)) == M*slope and vp(e_k(c)) >= M*slope + v
    """
    val_checks = 0
    odd_split_checks = 0
    even_split_checks = 0
    N = 60
    for k in range(2, 122, 2):
        T, R = T_and_R_tables(k, N)
        for p in (2, 3, 5, 7):
            v = vp_int(k, p)
            q = p ** (v + 1)
            if q > N:
                continue
            slope = (q - 1) // (p - 1) - (v + 1)
            for M in range(1, N // q + 1):
                for r in (0, 1):
                    c = M * q + r
                    if c > N:
                        continue
                    exp_v = M * slope
                    assert T[c] != 0 and R[c] != 0
                    assert vp_int(T[c], p) == exp_v
                    assert vp_int(R[c], p) == exp_v
                    # Verify Legendre identity too
                    assert vp_int(math.factorial(c), p) - (v + 1) * M - vp_int(math.factorial(M), p) == exp_v
                    val_checks += 1
                    e_kc = (R[c] + T[c]) // 2
                    o_kc = (R[c] - T[c]) // 2
                    assert (R[c] + T[c]) % 2 == 0 and (R[c] - T[c]) % 2 == 0
                    if p > 2:
                        assert vp_int(e_kc, p) == exp_v
                        if o_kc != 0:
                            assert vp_int(o_kc, p) >= exp_v + v + 1 + vp_int(M, p)
                        odd_split_checks += 1
                    else:
                        if M % 2 == 0:
                            assert vp_int(e_kc, 2) == exp_v
                            if o_kc != 0:
                                assert vp_int(o_kc, 2) >= exp_v + v + vp_int(M, 2)
                        else:
                            assert vp_int(o_kc, 2) == exp_v
                            if e_kc != 0:
                                assert vp_int(e_kc, 2) >= exp_v + v
                        even_split_checks += 1
    return {
        "exact_valuation_checks": val_checks,
        "odd_prime_parity_split_checks": odd_split_checks,
        "prime2_parity_split_checks": even_split_checks,
    }


def verify_235_smooth_classification():
    """
    Complete unconditional classification of zeros of T_k(c) for ALL {2,3,5}-smooth even k = 2^a 3^b 5^d (a >= 1).
    By Stormer's theorem (1897), the complete list of consecutive {2,3,5}-smooth pairs (c-1, c) is:
      c in {2, 3, 4, 5, 6, 9, 10, 16, 25, 81}.
    Since max c = 81, divisors of k <= 81 depend ONLY on (min(a,6), min(b,4), min(d,2)) -> 6*5*3 = 90 cases.
    """
    stormer_c = [2, 3, 4, 5, 6, 9, 10, 16, 25, 81]
    # Expected minimal thresholds (a, b, d) for each c (None means NEVER zero)
    expected_thresholds = {
        2: (1, 0, 0),   # 2 | k
        3: (1, 1, 0),   # 6 | k
        4: (2, 1, 0),   # 12 | k
        5: (2, 0, 1),   # 20 | k
        6: (1, 1, 1),   # 30 | k
        9: (3, 2, 0),   # 72 | k
        10: (1, 2, 1),  # 90 | k
        16: (4, 2, 1),  # 720 | k (strictly sharper than 16*15 = 240!)
        25: None,       # NEVER zero for any {2,3,5}-smooth k!
        81: None,       # NEVER zero for any {2,3,5}-smooth k!
    }
    cases_checked = 0
    zeros_found = {c: 0 for c in stormer_c}
    for a in range(1, 7):
        for b in range(0, 5):
            for d in range(0, 3):
                k = (2 ** a) * (3 ** b) * (5 ** d)
                T, _ = T_and_R_tables(k, 81)
                cases_checked += 1
                for c in stormer_c:
                    thr = expected_thresholds[c]
                    should_zero = (thr is not None) and (a >= thr[0] and b >= thr[1] and d >= thr[2])
                    is_zero = (T[c] == 0)
                    assert is_zero == should_zero, f"Mismatch at (a,b,d)=({a},{b},{d}), c={c}: got {is_zero}, exp {should_zero}"
                    if is_zero:
                        zeros_found[c] += 1
    # Also verify non-smoothness sanity: no other {2,3,5}-smooth consecutive pair up to 10000
    def is_235_smooth(x: int) -> bool:
        for p in (2, 3, 5):
            while x % p == 0:
                x //= p
        return x == 1

    pairs_found = [c for c in range(2, 10001) if is_235_smooth(c) and is_235_smooth(c - 1)]
    assert pairs_found == stormer_c
    return {
        "divisor_classes_checked": cases_checked,
        "stormer_pairs": stormer_c,
        "zeros_count_by_c": zeros_found,
        "thresholds_k": {str(c): (None if t is None else (2**t[0])*(3**t[1])*(5**t[2])) for c, t in expected_thresholds.items()},
    }


def verify_universal_non_monotonicity():
    """
    Verify Theorem 4:
      1. For m = 2^r (m in {2, 4, 8}): exact window
           p^A_m(2m + 2k) - p^A_m(2m + 2k + 1) = 2*(O_{2k+1} - O_{2k}) / (2^m * m!)
         for all 1 <= k <= m - 1, and unconditionally for ALL m = 2^r (r >= 1):
           p^A_m(2m + 2) - p^A_m(2m + 3) = +2 / (3 * 2^m * m!) > 0,
           p^A_m(2m + 4) - p^A_m(2m + 5) = -4 / (15 * 2^m * m!) < 0.
      2. For odd prime powers m = p^r (m in {3, 5, 7, 9}): exact alternating jumps
           p^A_m(p*j + 1) - p^A_m(p*j + 2) = kappa_j = binom(-1/p, j)
         for ALL 1 <= j <= m - 1, and in particular p^A_m(p+1) - p^A_m(p+2) = -1/p < 0.
    """
    even_results = {}
    for m in (2, 4, 8):
        N = 4 * m - 1
        O = [Fraction(0)] * (N + 1)
        O[0] = Fraction(1)
        for l in range(1, N + 1, 2):
            for d in range(N, l - 1, -1):
                O[d] += O[d - l] / l
        E = [Fraction(0)] * (N + 1)
        Et = [Fraction(0)] * (N + 1)
        E[0] = Fraction(1)
        Et[0] = Fraction(1)
        for l in range(2, N + 1, 2):
            if l * m > N:
                break
            fE = [Fraction(0)] * (N + 1)
            fEt = [Fraction(0)] * (N + 1)
            for i in range(0, N // (l * m) + 1):
                term = Fraction(1, (l ** (i * m)) * math.factorial(i * m))
                fE[i * m * l] = term
                fEt[i * m * l] = term if (i % 2 == 0) else -term
            E = poly_mul(E, fE, N)
            Et = poly_mul(Et, fEt, N)
        half_diff = [(E[n] - Et[n]) / 2 for n in range(N + 1)]
        # Verify e_{2s} == 0 for 2m < 2s < 4m
        for s in range(2 * m + 1, 4 * m):
            assert half_diff[s] == 0, f"Unexpected nonzero e_{s} for m={m}"
        B = poly_mul(O, half_diff, N)
        # Check exact window 1 <= k <= m - 1
        denom = (2 ** m) * math.factorial(m)
        for k in range(1, m):
            diff = 2 * (B[2 * m + 2 * k + 1] - B[2 * m + 2 * k])
            expected = 2 * (O[2 * k + 1] - O[2 * k]) / denom
            assert diff == expected, f"Window mismatch m={m}, k={k}"
        # Check k=1 and k=2 explicitly (even for m=2 where 2m+5 = 9 > 4m-1 = 7, extend N)
        N2 = max(N, 2 * m + 5)
        if N2 > N:
            O2 = [Fraction(0)] * (N2 + 1)
            O2[0] = Fraction(1)
            for l in range(1, N2 + 1, 2):
                for d in range(N2, l - 1, -1):
                    O2[d] += O2[d - l] / l
            E2 = [Fraction(0)] * (N2 + 1)
            Et2 = [Fraction(0)] * (N2 + 1)
            E2[0] = Fraction(1)
            Et2[0] = Fraction(1)
            for l in range(2, N2 + 1, 2):
                if l * m > N2:
                    break
                fE = [Fraction(0)] * (N2 + 1)
                fEt = [Fraction(0)] * (N2 + 1)
                for i in range(0, N2 // (l * m) + 1):
                    term = Fraction(1, (l ** (i * m)) * math.factorial(i * m))
                    fE[i * m * l] = term
                    fEt[i * m * l] = term if (i % 2 == 0) else -term
                E2 = poly_mul(E2, fE, N2)
                Et2 = poly_mul(Et2, fEt, N2)
            hd2 = [(E2[n] - Et2[n]) / 2 for n in range(N2 + 1)]
            B2 = poly_mul(O2, hd2, N2)
        else:
            B2 = B
        d1 = 2 * (B2[2 * m + 3] - B2[2 * m + 2])
        d2 = 2 * (B2[2 * m + 5] - B2[2 * m + 4])
        assert d1 == Fraction(2, 3 * denom)
        assert d2 == Fraction(-4, 15 * denom)
        even_results[str(m)] = {"jump_1": str(d1), "jump_2": str(d2), "window_verified_up_to_k": m - 1}

    # Odd prime powers m = p^r
    odd_results = {}
    for p, r in ((3, 1), (5, 1), (7, 1), (3, 2)):
        m = p ** r
        # Compute kappa_j up to j = m via exact series (1 + y)^{-1/p} * prod_{i>=1} exp_m((-1)^{i+1} y^i / (p*i))
        J = m
        # (1 + y)^{-1/p}
        base = [Fraction(1)]
        for j in range(1, J + 1):
            base.append(base[-1] * (Fraction(-1, p) - (j - 1)) / j)
        kappa = list(base)
        for i in range(1, J + 1):
            if i * m > J:
                break
            fac = [Fraction(0)] * (J + 1)
            for t in range(0, J // (i * m) + 1):
                sgn = 1 if (((i + 1) * t * m) % 2 == 0) else -1
                fac[t * i * m] = Fraction(sgn, ((p * i) ** (t * m)) * math.factorial(t * m))
            kappa = poly_mul(kappa, fac, J)
        # Check exact binom(-1/p, j) for ALL 1 <= j <= m - 1
        for j in range(1, m):
            num = 1
            for t in range(j):
                num *= (t * p + 1)
            expected = Fraction(((-1) ** j) * num, (p ** j) * math.factorial(j))
            assert kappa[j] == expected, f"Odd kappa mismatch p={p}, r={r}, j={j}"
            # Verify alternating sign
            assert (kappa[j] < 0) == (j % 2 == 1)
        # Check j = m receives the first exp_m correction +1/(p^m * m!) (since i=1 has (-1)^2 = +1)
        assert kappa[m] - base[m] == Fraction(1, (p ** m) * math.factorial(m))
        odd_results[f"{p}^{r}"] = {
            "kappa_1": str(kappa[1]),
            "exact_binom_verified_1_to": m - 1,
            "first_exp_m_shift_at_m": str(kappa[m] - base[m]),
        }
    return {"even_prime_powers": even_results, "odd_prime_powers": odd_results}


def main():
    r1 = verify_artin_hasse_factorization()
    r2 = verify_exact_valuation_and_parity_split()
    r3 = verify_235_smooth_classification()
    r4 = verify_universal_non_monotonicity()

    payload = {
        "target": "arXiv:2611.38356 (Luis Manuel Rivera, On the parity of kth roots of permutations)",
        "theorem1_artin_hasse_factorization": r1,
        "theorem1_and_2_exact_valuations_and_parity_split": r2,
        "theorem3_235_smooth_complete_zero_classification": r3,
        "theorem4_universal_non_monotonicity_pA_m": r4,
        "status": "ALL PASS",
    }
    blob = json.dumps(payload, sort_keys=True, indent=2).encode("utf-8")
    sha = hashlib.sha256(blob).hexdigest()
    payload["sha256"] = sha

    cert_dir = pathlib.Path(__file__).resolve().parent.parent / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)
    cert_path = cert_dir / "permutation_roots_conj_t_cert.json"
    cert_path.write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(payload, indent=2))
    print(f"SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
