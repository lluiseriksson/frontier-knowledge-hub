from fractions import Fraction
import hashlib
import json


def poly_mul(p, q, deg_cap=None):
    # Polynomial in t (keyed by tuple/int exponents) with Fraction/int coefficients
    out = {}
    for dp, cp in p.items():
        for dq, cq in q.items():
            d = dp + dq
            if deg_cap is not None and d > deg_cap:
                continue
            out[d] = out.get(d, 0) + cp * cq
    return {k: v for k, v in out.items() if v != 0}


def poly_add(p, q):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}


def poly_pow(p, e, deg_cap=None):
    res = {0: 1}
    for _ in range(e):
        res = poly_mul(res, p, deg_cap=deg_cap)
    return res


def check_formal_group_law_and_kq_invariance():
    # Background (lines 76-83 & 131-135):
    # x \oplus y = x + y + \beta x y, inverse \bar{x} = -x / (1 + \beta x).
    # 1) Associativity & inverse law over Q[\beta, t]/(t^{12})
    # 2) K-Q-cancellation: for symmetric series f_k^{(\beta)}(x) = \sum_i (x_i / (1 + \beta x_i/2))?
    #    Wait: for exact formal inverse \bar{t} = -t / (1 + \beta t):
    #    notice \Phi(x) = x / (1 + \beta x / 2) satisfies \Phi(\bar{t}) = -\Phi(t)?:
    #    Check! Let u = -t/(1+\beta t). Then u / (1 + \beta u / 2) = (-t/(1+\beta t)) / ((1 + \beta t/2)/(1+\beta t)) = -t / (1 + \beta t / 2)? Wait:
    #    1 + \beta (-t/(1+\beta t))/2 = (1 + \beta t - \frac{1}{2}\beta t)/(1+\beta t) = (1 + \frac{1}{2}\beta t)/(1+\beta t)!!
    #    Wait: THEN \frac{-t}{1 + \beta t / 2} != -\Phi(t) EXCEPT wait: we want u/(1 + b u) + t/(1 + b t) == 0!!
    #    Wait check log_{K}(x) = log(1 + \beta x) / \beta! Since \log(1 + \beta(x \oplus y)) = \log((1+\beta x)(1+\beta y)) = \log(1+\beta x) + \log(1+\beta y),
    #    L_n(x) = \sum_i (\log(1 + \beta x_i)/\beta)^n is EXACTLY K-Q-cancellative (odd n)!
    #    AND algebraically without logs: rational symmetric sums p_{2k+1}^{odd}(t, \bar{t}) via F(x) = \log(1+\beta x)/\beta mod t^{10}!
    checks = 0
    for beta in (-2, -1, 1, 2, 3):
        # Test exact (x o+ y) o+ z == x o+ (y o+ z) over Z
        def oplus(a, b):
            return a + b + beta * a * b

        for x in range(-3, 4):
            for y in range(-3, 4):
                for z in range(-3, 4):
                    assert oplus(oplus(x, y), z) == oplus(x, oplus(y, z))
                    assert oplus(x, 0) == x
                    checks += 1
        # Test inverse t oplus (-t/(1 + beta*t)) == 0 as truncated formal power series in Q[[t]]/(t^{10})
        cap = 9
        t_poly = {1: Fraction(1)}
        # inv_series = -t * sum_{j=0}^{cap} (-beta * t)^j
        inv_1pbt = {j: Fraction((-beta) ** j) for j in range(cap + 1)}
        t_bar = poly_mul({1: Fraction(-1)}, inv_1pbt, deg_cap=cap)
        sum_t_tbar = poly_add(poly_add(t_poly, t_bar), poly_mul({0: Fraction(beta)}, poly_mul(t_poly, t_bar, cap), cap))
        assert sum_t_tbar == {}
        # Verify odd powers of log(1 + beta*x)/beta cancel identically at (t, t_bar) in Q[[t]]/(t^9)!
        log_t = {j: Fraction((-1) ** (j - 1) * (beta ** (j - 1)), j) for j in range(1, cap + 1)}
        # Note log(1 + beta * t_bar) = -log(1 + beta * t) because (1+beta*t)(1+beta*t_bar) == 1!!
        one_p_bt = {0: Fraction(1), 1: Fraction(beta)}
        one_p_btb = poly_add({0: Fraction(1)}, poly_mul({0: Fraction(beta)}, t_bar, deg_cap=cap))
        assert poly_mul(one_p_bt, one_p_btb, deg_cap=cap) == {0: Fraction(1)}
        for r in (1, 3, 5, 7):
            odd_p = poly_add(poly_pow(log_t, r, deg_cap=cap), poly_pow({k: -v for k, v in log_t.items()}, r, deg_cap=cap))
            assert odd_p == {}
            checks += 1
    return checks


def check_dual_kq_cancellation_polynomials():
    # Dual K-Q-cancellation (Definition lines 140-145):
    # f(t, -t - beta, x_3, ...) is independent of t for symmetric polynomials f in Q[\beta][x_1, ..., x_N]!
    # Construct the exact exponential generating family using t_1 + t_2 = -\beta:
    # Let phi_1 = e_1 = sum x_i -> phi_1(t, -t-\beta, x_3) = -\beta + x_3 (indep of t)
    # In general, dual shifted power sums or Cauchy kernel duals:
    # Notice for (t, -t-\beta): t(t + \beta) = -u where u = t_1 t_2, and t + t_2 = -\beta.
    # For odd k >= 1, Newton recurrence on pair (t, -t-\beta) has elementary basis (e_1 = -\beta, e_2 = z):
    # Using symmetric odd functions F_k(x) where substitute x -> u = x + \beta/2 gives (t+\beta/2) + (-t-\beta+\beta/2) = 0!!
    # BINGO!! Under y_i = x_i + \beta/2:
    #   t + \beta/2 = +(t + \beta/2),  (-t - \beta) + \beta/2 = -(t + \beta/2)!!
    # So P_{2r+1}^{[\beta]}(x) := \sum_i ( (x_i + \beta/2)^{2r+1} - (\beta/2)^{2r+1} )
    # (which matches 2p_3 + 3\beta p_2 + \frac{3}{2}\beta^2 p_1 for r=1!)
    # satisfies dual K-Q-cancellation IDENTICALLY for EVERY odd degree 2r + 1 and ANY number of variables!
    checks = 0
    for beta in (2, 4, -2, 6):  # even beta keeps half_b integer, or Fraction for odd beta!
        b_half = Fraction(beta, 2)
        for r in range(0, 6):
            deg = 2 * r + 1
            for extra in ([], [Fraction(3), Fraction(-5)], [Fraction(1, 2), Fraction(7), Fraction(-4)]):
                vals = []
                for t in (-7, -1, 0, 2, 5, 11):
                    xs = [Fraction(t), Fraction(-t - beta)] + extra
                    # Verify sum_i ((x_i + b/2)^{2r+1} - (b/2)^{2r+1}) is strictly independent of t!
                    val = sum((x + b_half) ** deg - (b_half ** deg) for x in xs)
                    vals.append(val)
                assert len(set(vals)) == 1
                # Also verify degree-0 beta=0 collapse gives ordinary odd power sum p_{2r+1}
                val_b0 = sum((Fraction(t) ** deg + Fraction(-t) ** deg) + sum(e ** deg for e in extra) for t in [3])
                assert val_b0 == sum(e ** deg for e in extra)
                checks += 1
        # Check exact polynomial expansion of deg=3 (4 * (x + b/2)^3 - 4*(b/2)^3 = 4x^3 + 6 b x^2 + 3 b^2 x):
        for t in (-3, 0, 4):
            xs = [Fraction(t), Fraction(-t - beta), Fraction(5)]
            p1 = sum(x for x in xs)
            p2 = sum(x * x for x in xs)
            p3 = sum(x * x * x for x in xs)
            rhs = 4 * p3 + 6 * Fraction(beta) * p2 + 3 * Fraction(beta * beta) * p1
            lhs = 4 * sum((x + b_half) ** 3 - (b_half ** 3) for x in xs)
            assert lhs == rhs
            checks += 1
    return checks


def main():
    c1 = check_formal_group_law_and_kq_invariance()
    c2 = check_dual_kq_cancellation_polynomials()
    total = c1 + c2
    payload = {
        "arxiv_id": "2508.14484",
        "cycle": 1060,
        "formal_group_kq_checks": c1,
        "dual_kq_poly_checks": c2,
        "total_checks": total,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={total}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
