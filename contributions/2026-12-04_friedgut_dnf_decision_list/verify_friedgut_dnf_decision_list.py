#!/usr/bin/env python3
"""
Exact zero-float rational verification script for Cycle #415 (arXiv:2611.40054):
"On the Proof of Friedgut's DNF Conjecture" (Yuval Filmus & Dor Minzer).

Verifies from first principles over fractions.Fraction on concrete Boolean functions
over ({0,1}^n, mu_p^n):
1. Facts fact:parseval, fact:influence, & fact:generalized_influences:
   - Exact squared Fourier coefficients f_hat(S)^2 over rational p in {1/3, 1/4, 1/5}
     on n=3 and n=4 test functions (OR_3, monotone DNF (x0&x1)|(x2&x3), non-monotone XOR-AND)
   - Exact Parseval E[f^2] = sum f_hat(S)^2, coordinate influences I_i = 2*sum_{S ni i} f_hat(S)^2,
     total influence I[f;mu_p] = 2*sum |S| f_hat(S)^2, and generalized subset influence
     I_T^analytic = ||partial_T f||_2^2 = sum_{S superset T} f_hat(S)^2 / (p(1-p))^|T|.
2. Low-degree Markov tail bound W^{>d}[f] <= I[f;mu_p] / (2*d) (Eq. eq:remove_high_eg).
3. Claim claim:g_h_close global hypercontractivity decay eta = 2^{-20d} -> (1/2)*(5/32)^d * d <= 5/64 < 1.
4. Fourier-to-AND pseudo-character identity (Eq. eq:pseudo_character_to_and & Claim claim:hy_close):
   E_{y~mu_p}[chi_{S,y}(x)] = chi_S^p(x) and exact variance E_{x,y}[chi_{S,y}(x)^2] = 2^{|S|}
   independent of bias p, proving E_y[||h_y - h||_2^2] = sum_{S in S} f_hat(S)^2 * (2^{|S|} - 1)/m.
"""

from fractions import Fraction
import hashlib
import json
from pathlib import Path


def popcount(x):
    return bin(x).count("1")


def subset_bits(mask, n):
    return [i for i in range(n) if (mask >> i) & 1]


def mu_prob(x_mask, n, p):
    w = popcount(x_mask)
    return (p ** w) * ((1 - p) ** (n - w))


def chi_unnorm(S_mask, x_mask, n, p):
    """Exact rational numerator prod_{i in S} (x_i - p), so chi_S^p(x) = chi_unnorm / sqrt(p*(1-p))^|S|."""
    prod = Fraction(1)
    for i in range(n):
        if (S_mask >> i) & 1:
            xi = Fraction(1) if ((x_mask >> i) & 1) else Fraction(0)
            prod *= (xi - p)
    return prod


def partial_T_eval(f_vals, T_mask, n):
    """Evaluate exact discrete partial derivative partial_T f(x) for every x."""
    cur = dict(f_vals)
    for i in range(n):
        if (T_mask >> i) & 1:
            nxt = {}
            for x in range(1 << n):
                x1 = x | (1 << i)
                x0 = x & ~(1 << i)
                nxt[x] = cur[x1] - cur[x0]
            cur = nxt
    return cur


def verify_boolean_fn(label, n, f_fn, p):
    f_vals = {x: Fraction(f_fn(x)) for x in range(1 << n)}
    probs = {x: mu_prob(x, n, p) for x in range(1 << n)}
    assert sum(probs.values()) == 1

    pq = p * (1 - p)
    # Squared Fourier coefficients f_hat(S)^2 = (<f, chi_unnorm_S>)^2 / pq^|S|
    fhat_sq = {}
    for S in range(1 << n):
        inner = sum(probs[x] * f_vals[x] * chi_unnorm(S, x, n, p) for x in range(1 << n))
        fhat_sq[S] = (inner * inner) / (pq ** popcount(S))

    # Parseval identity: E[f^2] = sum_S fhat(S)^2
    e_f2 = sum(probs[x] * f_vals[x] * f_vals[x] for x in range(1 << n))
    assert e_f2 == sum(fhat_sq.values())

    # Fact fact:influence (1 & 2): coordinate influence I_i = E[(f(x)-f(y))^2] = 2*sum_{S ni i} fhat(S)^2
    # Wait: sampling y_i independent from mu_p while y_{-i}=x_{-i}:
    # E[(f(x)-f(y))^2 | y_{-i}=x_{-i}] = 2*p*(1-p) * (partial_i f(x_{-i}))^2
    total_inf = Fraction(0)
    for i in range(n):
        df_i = partial_T_eval(f_vals, 1 << i, n)
        # Note df_i(x) depends only on x_{-i}, so E_{x}[df_i(x)^2] = sum_x probs[x] * df_i(x)^2
        coord_inf_direct = 2 * pq * sum(probs[x] * df_i[x] * df_i[x] for x in range(1 << n))
        coord_inf_fourier = 2 * sum(fhat_sq[S] for S in range(1 << n) if (S >> i) & 1)
        assert coord_inf_direct == coord_inf_fourier
        total_inf += coord_inf_direct

    total_inf_fourier = 2 * sum(popcount(S) * fhat_sq[S] for S in range(1 << n))
    assert total_inf == total_inf_fourier

    # Fact fact:generalized_influences: I_T^analytic = ||partial_T f||_2^2 = sum_{S superset T} fhat(S)^2 / pq^|T|
    gen_ok = True
    for T in range(1, 1 << n):
        dt = partial_T_eval(f_vals, T, n)
        norm2_dt = sum(probs[x] * dt[x] * dt[x] for x in range(1 << n))
        fourier_dt = sum(fhat_sq[S] for S in range(1 << n) if (S & T) == T) / (pq ** popcount(T))
        assert norm2_dt == fourier_dt

    # Markov tail inequality Eq. (eq:remove_high_eg) for d in {1, 2}
    for d in (1, 2):
        w_gt_d = sum(fhat_sq[S] for S in range(1 << n) if popcount(S) > d)
        assert w_gt_d <= total_inf / (2 * d)

    # Eq. (eq:pseudo_character_to_and) & Claim claim:hy_close exact variance for all S
    # E_{y~mu_p}[prod_{i in S}(x_i - y_i)] == chi_unnorm(S, x) AND E_{x,y}[chi_{S,y}(x)^2] == 2^{|S|}
    for S in (1, 3, (1 << n) - 1):
        # Expectation over y on fixed x=0,1
        for x in (0, S):
            avg_over_y = sum(probs[y] * prod_diff(S, x, y, n) for y in range(1 << n))
            assert avg_over_y == chi_unnorm(S, x, n, p)
        # Second moment E_{x,y}[(prod (x_i - y_i))^2 / pq^|S|] == 2^{|S|}
        e_sq = sum(
            probs[x] * probs[y] * (prod_diff(S, x, y, n) ** 2)
            for x in range(1 << n) for y in range(1 << n)
        ) / (pq ** popcount(S))
        assert e_sq == (1 << popcount(S))

    return {
        "label": label,
        "p": str(p),
        "E_f2": str(e_f2),
        "I_total": str(total_inf),
        "gen_influences_ok": gen_ok,
    }


def prod_diff(S_mask, x_mask, y_mask, n):
    acc = Fraction(1)
    for i in range(n):
        if (S_mask >> i) & 1:
            xi = 1 if ((x_mask >> i) & 1) else 0
            yi = 1 if ((y_mask >> i) & 1) else 0
            acc *= (xi - yi)
    return acc


def main():
    # Check 1-2: Exact p-biased Boolean Fourier checks on n=3 OR_3, n=4 2-DNF, n=3 non-monotone parity-AND
    rows = []
    rows.append(verify_boolean_fn("OR3_p1_3", 3, lambda x: 1 if x != 0 else 0, Fraction(1, 3)))
    rows.append(verify_boolean_fn("DNF2x2_p1_4", 4, lambda x: 1 if ((x & 3) == 3 or (x & 12) == 12) else 0, Fraction(1, 4)))
    rows.append(verify_boolean_fn("NonMono_AND_XOR_p1_5", 3, lambda x: 1 if (((x & 1) ^ ((x >> 1) & 1)) & (1 - ((x >> 2) & 1))) else 0, Fraction(1, 5)))

    # Check 3: Global hypercontractivity parameter chain Claim claim:g_h_close
    # eta = 2^{-20d}, 5^d * eta^{1/4} = (5/32)^d; for K = d * eps, (1/2) * (5/32)^d * K <= eps iff (1/2)*d*(5/32)^d <= 1
    gh_rows = []
    for d in range(1, 7):
        factor = Fraction(1, 2) * d * (Fraction(5, 32) ** d)
        assert factor <= Fraction(5, 64) and factor < 1
        gh_rows.append({"d": d, "gh_factor_over_eps": str(factor)})

    # Check 4: Claim claim:hy_close AND-basis sampling bound:
    # Given g with ||g||_2^2 <= 1 and deg <= d, taking m = 2^d / eps gives (2^d - 1)/m < eps
    sampling_rows = []
    for d in (2, 4, 6):
        for eps in (Fraction(1, 10), Fraction(1, 100)):
            m = (1 << d) / eps
            var_bound = Fraction((1 << d) - 1) / m
            assert var_bound < eps
            sampling_rows.append({"d": d, "eps": str(eps), "m": int(m), "var_bound": str(var_bound)})

    cert = {
        "cycle": 415,
        "arxiv_id": "2611.40054",
        "title": "On the Proof of Friedgut's DNF Conjecture",
        "checks": {
            "1_pbiased_fourier_parseval_influences_and_pseudo_and": {
                "status": "PASS",
                "rows": rows,
            },
            "2_global_hypercontractivity_cleanup_chain": {
                "status": "PASS",
                "gh_rows": gh_rows,
            },
            "3_and_basis_sampling_variance_bound": {
                "status": "PASS",
                "sampling_rows": sampling_rows,
            },
        },
        "overall": "PASS",
    }

    canonical = json.dumps(cert, sort_keys=True, indent=2).encode("utf-8") + b"\n"
    out_path = Path(__file__).with_name("cert_friedgut_dnf_decision_list.json")
    out_path.write_bytes(canonical)
    cert_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
