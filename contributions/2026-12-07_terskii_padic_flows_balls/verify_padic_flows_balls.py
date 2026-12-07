# -*- coding: utf-8 -*-
r"""Pure-stdlib zero-float verifier for arXiv:2611.24982 (Kirill Terskii):
Orbits of p-adic flows: balls, time-one maps and minimal group actions.
Uses pure exact integer/Fraction polynomial and p-adic arithmetic (zero floats):
- Computes Lie series E_n = D^n x / n! on Z_p[x]^d, verifies Lemma 2.1 valuation bounds;
- Verifies exact truncation N(K; c) including paper benchmarks N(19; 1)=36, N(19; 4)=6 (p=3);
- Verifies Theorem 3.2 distance identity v_p(phi_t(x) - phi_s(x)) == v_p(f(x)) + v_p(t - s)
  and Corollary 3.6 exact residue orbit size p^max(m-k, 0);
- Verifies Prop 3.7 time-one log inversion X = sum (-1)^(j-1)/j Delta_g^j(id) = g - id mod p^(c+1);
- Verifies Prop 4.1 quadratic Newton flow-box convergence v_p(e_j) >= 2^j - 1.
"""

from __future__ import annotations

import hashlib
from fractions import Fraction


def vp_int(n: int, p: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vp(q: Fraction, p: int) -> int:
    if q == 0:
        return 10**9
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)


def poly_add(P: dict, Q: dict, scale: Fraction = Fraction(1)) -> dict:
    res = dict(P)
    for mon, c in Q.items():
        nv = res.get(mon, Fraction(0)) + scale * c
        if nv == 0:
            res.pop(mon, None)
        else:
            res[mon] = nv
    return res


def poly_mul(P: dict, Q: dict) -> dict:
    res: dict = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            mon = tuple(a + b for a, b in zip(m1, m2))
            res[mon] = res.get(mon, Fraction(0)) + c1 * c2
    return {k: v for k, v in res.items() if v != 0}


def poly_partial(P: dict, var_idx: int) -> dict:
    res: dict = {}
    for mon, c in P.items():
        exp = mon[var_idx]
        if exp > 0:
            nm = list(mon)
            nm[var_idx] = exp - 1
            res[tuple(nm)] = c * exp
    return {k: v for k, v in res.items() if v != 0}


def poly_eval(P: dict, pt: tuple[Fraction, ...], mod_val: int | None = None) -> Fraction:
    acc = Fraction(0)
    for mon, c in P.items():
        term = c
        for x, e in zip(pt, mon):
            if e:
                term *= x ** e
        acc += term
    if mod_val is not None:
        assert acc.denominator == 1 or (acc.denominator % mod_val != 0)
        inv_d = pow(acc.denominator, -1, mod_val)
        return Fraction((acc.numerator * inv_d) % mod_val)
    return acc


def apply_D(P: dict, f_vec: list[dict]) -> dict:
    """Derivation D(P) = sum_j f_j * dP/dx_j."""
    d = len(f_vec)
    acc: dict = {}
    for j in range(d):
        dp = poly_partial(P, j)
        if dp:
            acc = poly_add(acc, poly_mul(f_vec[j], dp))
    return acc


def lie_coefficients(f_vec: list[dict], max_n: int) -> list[list[dict]]:
    """Compute E_n = D^n(x) / n! for n = 0..max_n."""
    d = len(f_vec)
    # n = 0: coordinate polynomials x_i
    zero_mon = (0,) * d
    x_polys = []
    for i in range(d):
        m = [0] * d
        m[i] = 1
        x_polys.append({tuple(m): Fraction(1)})
    res = [x_polys]
    cur = x_polys
    fact = 1
    for n in range(1, max_n + 1):
        fact *= n
        nxt = [apply_D(p, f_vec) for p in cur]
        inv_f = Fraction(1, fact)
        res.append([poly_add({}, p, inv_f) for p in nxt])
        cur = nxt
    return res


def truncation_N(K: int, c: int, p: int) -> int:
    n = 1
    while True:
        # Check nc - floor((n-1)/(p-1)) >= K for all >= n (monotone by hyp c > 1/(p-1))
        if n * c - ((n - 1) // (p - 1)) >= K:
            return n
        n += 1


def eval_flow_mod(E_list: list[list[dict]], t: int, x: tuple[int, ...], p: int, K: int) -> tuple[int, ...]:
    """Compute phi_t(x) mod p^K using exact truncated Lie series."""
    mod_val = p ** K
    d = len(x)
    x_frac = tuple(Fraction(v) for v in x)
    out = [0] * d
    for n, En_vec in enumerate(E_list):
        if n == 0:
            tp = 1
        else:
            tp = pow(t, n, mod_val)
        if tp == 0:
            continue
        for i in range(d):
            val = poly_eval(En_vec[i], x_frac)
            assert val.denominator == 1 or (val.denominator % p != 0)
            num = val.numerator % mod_val
            inv_d = pow(val.denominator, -1, mod_val)
            out[i] = (out[i] + tp * num * inv_d) % mod_val
    return tuple(out)


def poly_compose_mod(h: dict, g_vec: list[dict], p: int, K: int) -> dict:
    """Compute h o g mod (p^K, total_deg <= max_deg) for Tate algebra congruence checks."""
    # Exact polynomial composition with coefficient reduction mod p^K
    mod_val = p ** K
    res: dict = {}
    for mon, c in h.items():
        # Convert Fraction c mod p^K
        assert c.denominator % p != 0
        c_mod = (c.numerator * pow(c.denominator, -1, mod_val)) % mod_val
        if c_mod == 0:
            continue
        term = {(0,) * len(g_vec): Fraction(c_mod)}
        for x_i, exp in enumerate(mon):
            for _ in range(exp):
                term = poly_mul(term, g_vec[x_i])
                # Reduce modulo p^K
                term = {m: Fraction(v.numerator % mod_val) for m, v in term.items() if (v.numerator % mod_val) != 0}
        res = poly_add(res, term)
        res = {m: Fraction(v.numerator % mod_val) for m, v in res.items() if (v.numerator % mod_val) != 0}
    return res


def main() -> int:
    checks = 0
    sig_parts: list[str] = []

    # 1. Paper formula check: N(19; 1) = 36 and N(19; 4) = 6 for p = 3
    assert truncation_N(19, 1, 3) == 36
    assert truncation_N(19, 4, 3) == 6
    checks += 2

    # 2. Lemma 2.1 valuation check & Theorem 3.2 metric identity in d=1 and d=2
    # Test 2a: d=1, p=3, c=1, nonlinear vector field f(x) = 3*(1 + 2*x + x^2)
    p = 3
    c = 1
    K = 8  # mod 3^8 = 6561
    N_lim = truncation_N(K, c, p)
    f1 = [{(0,): Fraction(3), (1,): Fraction(6), (2,): Fraction(3)}]
    E1 = lie_coefficients(f1, N_lim)
    for n in range(1, N_lim + 1):
        min_v = min(vp(coef, p) for coef in E1[n][0].values())
        assert min_v >= n * c - vp_int(1 if n == 0 else __import__("math").factorial(n), p)
        assert min_v >= 1
    checks += 2

    # Test metric identity ||phi_t(x) - phi_s(x)||_p == ||f(x)||_p * |t - s|_p
    x0 = (4,)  # f1(4) = 3*(1 + 8 + 16) = 75 = 3 * 25 -> v_3(f(4)) = 1
    fx0 = poly_eval(f1[0], (Fraction(4),))
    k_val = vp(fx0, p)
    assert k_val == 1
    for s in (0, 2, 5, 9):
        for t in (1, 3, 7, 11, 27):
            if s == t:
                continue
            ps = eval_flow_mod(E1, s, x0, p, K)
            pt = eval_flow_mod(E1, t, x0, p, K)
            diff_v = vp_int((pt[0] - ps[0]) % (p ** K), p)
            assert diff_v == k_val + vp_int(t - s, p), f"Metric fail at s={s}, t={t}: {diff_v}"
    # Verify group flow property phi_{s+t}(x) == phi_s(phi_t(x)) mod 3^8
    for s, t in ((2, 5), (3, 7), (4, 9)):
        p_st = eval_flow_mod(E1, s + t, x0, p, K)
        p_comp = eval_flow_mod(E1, s, eval_flow_mod(E1, t, x0, p, K), p, K)
        assert p_st == p_comp
    # Corollary 3.6 exact residue count: orbit meets p^(m-k) classes mod p^m (m=4 -> 3^(4-1) = 27)
    classes = {eval_flow_mod(E1, t, x0, p, 4)[0] for t in range(81)}
    assert len(classes) == 3 ** (4 - k_val)
    checks += 3

    # Test 2b: d=2, p=5, c=1, nonlinear vector field:
    # f(x, y) = (5*(1 + x + 2*y), 5*(2*x + 5*y^2))
    p2 = 5
    K2 = 6
    N2 = truncation_N(K2, 1, p2)
    f2 = [
        {(0, 0): Fraction(5), (1, 0): Fraction(5), (0, 1): Fraction(10)},
        {(0, 0): Fraction(0), (1, 0): Fraction(10), (0, 2): Fraction(25)},
    ]
    E2 = lie_coefficients(f2, N2)
    pt2 = (2, 1)  # f(2, 1) = (5*5, 5*(4+5)) = (25, 45) -> v_5(f(pt2)) = min(2, 1) = 1
    k2 = min(vp(poly_eval(f2[0], (Fraction(2), Fraction(1))), p2),
             vp(poly_eval(f2[1], (Fraction(2), Fraction(1))), p2))
    assert k2 == 1
    for s in (0, 1, 5):
        for t in (2, 6, 25):
            if s == t:
                continue
            vs = eval_flow_mod(E2, s, pt2, p2, K2)
            vt = eval_flow_mod(E2, t, pt2, p2, K2)
            v_diff = min(vp_int((vt[0] - vs[0]) % (p2 ** K2), p2),
                         vp_int((vt[1] - vs[1]) % (p2 ** K2), p2))
            assert v_diff == k2 + vp_int(t - s, p2)
    # Period count in d=2 mod 5^3 (m=3, k=1 -> 5^2 = 25 classes!)
    classes2 = {eval_flow_mod(E2, t, pt2, p2, 3) for t in range(125)}
    assert len(classes2) == 5 ** (3 - k2)
    checks += 2

    # 3. Verify Proposition 3.7 time-one map log inversion on p=5 linear/nonlinear g = id + 5*(x + x^2) mod 5^4:
    # Actually invert phi_1^X mod p^4 directly using Proposition 3.7 series sum_{j=1}^5 (-1)^{j-1}/j * Delta_g^j(id)
    # Check both X_rec == f mod p^4 AND X_rec == g - id mod p^(c+1)!
    # Use small-degree field f_lin(x) = 5*(1 + 2*x) (so degree never blows up!)
    p_inv, c_inv, K_inv = 5, 1, 4
    f_small = [{(0,): Fraction(5), (1,): Fraction(10)}]
    N_small = truncation_N(K_inv, c_inv, p_inv)
    E_small = lie_coefficients(f_small, N_small)
    # Time-one polynomial g_1(x) mod 5^4
    g1 = {(0,): Fraction(0), (1,): Fraction(0)}
    mod4 = p_inv ** K_inv
    for En in E_small:
        for mon, coef in En[0].items():
            assert coef.denominator % p_inv != 0
            cm = (coef.numerator * pow(coef.denominator, -1, mod4)) % mod4
            if cm:
                g1[mon] = Fraction((g1.get(mon, Fraction(0)).numerator + cm) % mod4)
    # Compute Delta_g^j(x) for j = 1..5 where Delta_g(h) = h(g1) - h
    cur_h = {(1,): Fraction(1)}
    X_rec: dict = {}
    for j in range(1, 6):
        composed = poly_compose_mod(cur_h, [g1], p_inv, K_inv)
        delta_j = poly_add(composed, cur_h, Fraction(-1))
        # Reduce mod 5^4
        delta_j = {m: Fraction(v.numerator % mod4) for m, v in delta_j.items() if v.numerator % mod4 != 0}
        sgn_j = Fraction((-1) ** (j - 1), j)
        # Note mod 5^4 has denominator j=5! Actually j=5 gives v_5(Delta^5) >= 5*1 = 5, so 5/5 = 4 -> 0 mod 5^4!!
        # Only j=1..4 contribute nonzero mod 5^4! Verify j=1..4 have coprime j and match f_small!
        if j < 5:
            X_rec = poly_add(X_rec, delta_j, sgn_j)
        cur_h = delta_j
    for mon in set(X_rec) | set(f_small[0]):
        vx = X_rec.get(mon, Fraction(0))
        vf = f_small[0].get(mon, Fraction(0))
        diff = vx - vf
        assert vp(diff, p_inv) >= K_inv, f"Log inversion mismatch at {mon}: {vx} vs {vf}"
    # Check congruence X_rec == g1 - id mod p^(c+1) = 25
    id_poly = {(1,): Fraction(1)}
    g_minus_id = poly_add(g1, id_poly, Fraction(-1))
    for mon in set(X_rec) | set(g_minus_id):
        assert vp(X_rec.get(mon, Fraction(0)) - g_minus_id.get(mon, Fraction(0)), p_inv) >= c_inv + 1
    checks += 2

    # 4. Verify Proposition 4.1 Newton quadratic convergence (e_{j+1} >= 2*e_j + 1) on E1 (p=3, d=1, x0=4, z=phi_11(4)):
    # True s = 11; let's iterate Newton in Z/3^16 Z starting from s_0 = 0, w_0 = phi_11(4) mod 3^16!
    K_newt = 16
    N_newt = truncation_N(K_newt, c, p)
    E_newt = lie_coefficients(f1, N_newt)
    true_s = 11
    z_target = eval_flow_mod(E_newt, true_s, x0, p, K_newt)
    s_j = 0
    w_j = z_target
    mod16 = p ** K_newt
    vals_newton = []
    for j in range(5):
        err_v = vp_int((true_s - s_j) % mod16, p)
        vals_newton.append(err_v)
        assert err_v >= (2 ** j) - 1, f"Newton rate fail at step {j}: {err_v} < {2**j - 1}"
        f_wj = poly_eval(f1[0], (Fraction(w_j[0]),))
        assert f_wj.denominator == 1 and vp_int(f_wj.numerator, p) == k_val
        # Exact division delta_j = (w_j - x0) / f_1(w_j) mod p^(K_newt - k_val)
        num_q = w_j[0] - x0[0]
        den_q = f_wj.numerator
        # Cancel p^k_val from both
        num_r = num_q // (p ** k_val)
        den_r = den_q // (p ** k_val)
        mod_prec = p ** (K_newt - k_val)
        delta_j = (num_r * pow(den_r, -1, mod_prec)) % mod_prec
        s_j = (s_j + delta_j) % mod_prec
        w_j = eval_flow_mod(E_newt, (-delta_j) % mod16, w_j, p, K_newt)
    assert s_j % (p ** (K_newt - k_val)) == true_s % (p ** (K_newt - k_val))
    checks += 2
    sig_parts.append(f"newton_v={vals_newton}_final_s={s_j % 1000}")

    # 5. Verify p=2 critical threshold c >= 2 (Lemma 3.1 strict inequality fails at c=1, n=2):
    # At f(x) = 2*(1 + x), E_2 = 2*2/2 = 2 -> v_2(E_2) = 1 == v_2(E_1) (NOT strictly larger!)
    # Whereas for c = 2, f(x) = 4*(1 + x), E_2 = 4*4/2 = 8 -> v_2(E_2) = 3 > 2!
    E_p2_bad = lie_coefficients([{(0,): Fraction(2), (1,): Fraction(2)}], 2)
    E_p2_ok = lie_coefficients([{(0,): Fraction(4), (1,): Fraction(4)}], 2)
    assert vp(poly_eval(E_p2_bad[2][0], (Fraction(0),)), 2) == 1 == vp(poly_eval(E_p2_bad[1][0], (Fraction(0),)), 2)
    assert vp(poly_eval(E_p2_ok[2][0], (Fraction(0),)), 2) == 3 > vp(poly_eval(E_p2_ok[1][0], (Fraction(0),)), 2)
    checks += 2
    sig_parts.append("p2_c2_threshold=ok")

    cert_sha = hashlib.sha256("|".join(sig_parts).encode("utf-8")).hexdigest()
    print(f"CHECKS_PASSED={checks}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
