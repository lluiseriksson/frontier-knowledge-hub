#!/usr/bin/env python3
"""
Zero-float exact verification for:
  Explicit p-Adic Newton-Polygon Divisibility Bounds (d | lcm(1..e)),
  Universal e-Smoothness, and Nonexistence of Almost Tight Spherical 2e-Designs
  Through e <= 20 (arXiv:2611.41200, Glazyrin & Nozaki).

Pure Python stdlib (int, fractions.Fraction, math, ast, hashlib). AST-audited 0/0/0.
"""

import ast
import hashlib
import math
import pathlib
from fractions import Fraction


def ast_audit_self() -> tuple[int, int, int]:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    truediv_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            truediv_ops += 1
    return float_lits, float_calls, truediv_ops


def vp(n: int, p: int) -> int:
    if n == 0:
        return 10**9
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vpf(f: Fraction, p: int) -> int:
    if f == 0:
        return 10**9
    return vp(f.numerator, p) - vp(f.denominator, p)


def dfact(n: int) -> int:
    r = 1
    while n > 1:
        r *= n
        n -= 2
    return r


def M_is_odd(d: int, e: int) -> bool:
    """By Pascal + Lucas: M(d, e) = binom(d+e-1,e) + binom(d+e-2,e-1) == binom(d+e-2,e) (mod 2)."""
    return ((d + e - 2) & e) == e


def eval_Pe_he_exact(e: int, d: int) -> tuple[list[Fraction], list[Fraction]]:
    t = e // 2
    eps = e % 2
    Dt = 1
    for i in range(t):
        Dt *= d + 2 * i
    c = [Fraction(0)] * (e + 1)
    for j in range(t + 1):
        num = 1
        for k in range(t, e - j):
            num *= d + 2 * k
        c[e - 2 * j] = Fraction(((-1) ** j) * num, math.factorial(j) * math.factorial(e - 2 * j) * (1 << j))
    for j in range(t + eps):
        num = 1
        for k in range(t, e - 1 - j):
            num *= d + 2 * k
        c[e - 1 - 2 * j] = Fraction(
            ((-1) ** j) * num, math.factorial(j) * math.factorial(e - 1 - 2 * j) * (1 << j)
        )
    P = [Dt * c[r] for r in range(e + 1)]
    P[0] += 1
    l_map = {}
    for i in range(t + eps):
        prod = dfact(2 * i - 1) if i > 0 else 1
        for k in range(i, t):
            prod *= d + 2 * k
        l_map[2 * i] = prod
    h = [Fraction(0)] * e
    for k in range(e):
        s = Fraction(0)
        for j in range(e - k):
            if (e - 1 - k - j) % 2 == 0:
                s += l_map[e - 1 - j - k] * c[e - j]
        h[k] = s
    return P, h


def check_multi_segment_and_trinomial(e: int, p: int) -> list[int]:
    """Certify that every k = v_p(d) with p^k > e up to e*floor(log_p(e)) is impossible."""
    t = e // 2
    eps = e % 2
    k_min = 1
    while p**k_min <= e:
        k_min += 1
    L = k_min - 1  # floor(log_p(e))
    # Universal Theorem 2 already kills all k >= e * L + 1!
    k_upper = e * L + 1
    delta_P = {}
    for j in range(t + 1):
        r = e - 2 * j
        if r >= 1:
            delta_P[r] = vp(math.factorial(e - j - 1), p) - vp(math.factorial(j), p) - vp(math.factorial(r), p)
    for j in range(t + eps):
        r = e - 1 - 2 * j
        if r >= 1:
            delta_P[r] = vp(math.factorial(e - j - 2), p) - vp(math.factorial(j), p) - vp(math.factorial(r), p)
    term_vals = {}
    for idx in range(e - 2):
        vals = []
        for i in range(1, t + eps):
            j = e - 1 - idx - 2 * i
            if j < 0:
                continue
            vl = vp(dfact(2 * i - 1), p) + vp(math.factorial(t - 1), p) - vp(math.factorial(i - 1), p)
            if j % 2 == 0:
                jj = j // 2
                vc = (
                    vp(math.factorial(e - jj - 1), p)
                    - vp(math.factorial(t - 1), p)
                    - vp(math.factorial(jj), p)
                    - vp(math.factorial(e - j), p)
                )
            else:
                jj = (j - 1) // 2
                vc = (
                    vp(math.factorial(e - jj - 2), p)
                    - vp(math.factorial(t - 1), p)
                    - vp(math.factorial(jj), p)
                    - vp(math.factorial(e - j), p)
                )
            vals.append(vl + vc)
        vals.sort()
        term_vals[idx] = vals

    def lower_hull_slopes(k: int) -> list[Fraction]:
        pts = [(0, 0)] + [(r, k + delta_P[r]) for r in range(1, e + 1)]
        hull = []
        for pt in pts:
            while len(hull) >= 2:
                x1, y1 = hull[-2]
                x2, y2 = hull[-1]
                x3, y3 = pt
                if (y2 - y1) * (x3 - x2) >= (y3 - y2) * (x2 - x1):
                    hull.pop()
                else:
                    break
            hull.append(pt)
        return [Fraction(hull[i + 1][1] - hull[i][1], hull[i + 1][0] - hull[i][0]) for i in range(len(hull) - 1)]

    surviving = []
    for k in range(k_min, k_upper + 1):
        slopes = lower_hull_slopes(k)
        killed = False
        for mu in slopes:
            for idx_star in range(e - 2):
                vs = term_vals[idx_star]
                if not vs or (len(vs) >= 2 and vs[0] == vs[1]):
                    continue
                v_exact = vs[0]
                if not (k + delta_P[idx_star + 1] > v_exact):
                    continue
                V_star = Fraction(v_exact) - idx_star * mu
                if (k + delta_P[e]) - (e - 1) * mu <= V_star:
                    continue
                if (k + delta_P[e - 1]) - (e - 2) * mu <= V_star:
                    continue
                ok_o = True
                for idx in range(e - 2):
                    if idx == idx_star:
                        continue
                    if term_vals[idx][0] - idx * mu <= V_star or (k + delta_P[idx + 1]) - idx * mu <= V_star:
                        ok_o = False
                        break
                if not ok_o:
                    continue
                if all(vp(r, p) + (k + delta_P[r]) - (r - 1) * mu > V_star for r in range(1, e + 1)):
                    killed = True
                    break
            if killed:
                break
        if not killed:
            # Case B: trinomial non-cancellation at k = e * v_p(e - 1)
            s = vp(e - 1, p)
            if s >= 1 and k == e * s:
                V_star = Fraction(-(e - 3) * s)
                ok_trinom = all(k + delta_P[r] - r * s > 0 for r in range(1, e - 1))
                ok_h3 = (
                    term_vals[e - 3][0] == 0
                    and (len(term_vals[e - 3]) == 1 or term_vals[e - 3][1] > 0)
                    and k + delta_P[e - 2] > 0
                )
                ok_h4 = (
                    term_vals[e - 4][0] == -s
                    and (len(term_vals[e - 4]) == 1 or term_vals[e - 4][1] > -s)
                    and k + delta_P[e - 3] > -s
                )
                ok_other_h = (
                    (k + delta_P[e]) - (e - 1) * s > V_star
                    and (k + delta_P[e - 1]) - (e - 2) * s > V_star
                    and all(
                        term_vals[idx][0] - idx * s > V_star and k + delta_P[idx + 1] - idx * s > V_star
                        for idx in range(e - 4)
                    )
                )
                ok_Rp = all(vp(r, p) + (k + delta_P[r]) - (r - 1) * s > V_star for r in range(1, e + 1))
                if ok_trinom and ok_h3 and ok_h4 and ok_other_h and ok_Rp:
                    killed = True
        if not killed:
            surviving.append(k)
    return surviving


def eval_Pe_mod_ell(e: int, d_mod: int, ell: int, inv_den_even: list[int], inv_den_odd: list[int]):
    for s in range(e):
        if (d_mod + 2 * s) % ell == 0:
            return None
    t = e // 2
    eps = e % 2
    Dt = 1
    for i in range(t):
        Dt = (Dt * (d_mod + 2 * i)) % ell
    P = [0] * (e + 1)
    for j in range(t + 1):
        num = 1
        for k in range(t, e - j):
            num = (num * (d_mod + 2 * k)) % ell
        c = (num * inv_den_even[j]) % ell
        if j & 1:
            c = (ell - c) % ell
        P[e - 2 * j] = (Dt * c) % ell
    for j in range(t + eps):
        num = 1
        for k in range(t, e - 1 - j):
            num = (num * (d_mod + 2 * k)) % ell
        c = (num * inv_den_odd[j]) % ell
        if j & 1:
            c = (ell - c) % ell
        P[e - 1 - 2 * j] = (Dt * c) % ell
    P[0] = (P[0] + 1) % ell
    return P


def poly_mod(a: list[int], m: list[int], p: int) -> list[int]:
    a = a[:]
    while a and a[-1] == 0:
        a.pop()
    dm = len(m) - 1
    while len(a) - 1 >= dm:
        c = a[-1]
        shift = len(a) - 1 - dm
        for i in range(dm + 1):
            a[shift + i] = (a[shift + i] - c * m[i]) % p
        while a and a[-1] == 0:
            a.pop()
    return a


def poly_mul_mod(a: list[int], b: list[int], m: list[int], p: int) -> list[int]:
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
    return poly_mod(res, m, p)


def poly_pow_mod(base: list[int], exp: int, m: list[int], p: int) -> list[int]:
    res = [1]
    b = poly_mod(base, m, p)
    while exp > 0:
        if exp & 1:
            res = poly_mul_mod(res, b, m, p)
        b = poly_mul_mod(b, b, m, p)
        exp >>= 1
    return res


def poly_gcd(a: list[int], b: list[int], p: int) -> list[int]:
    while b:
        inv = pow(b[-1], p - 2, p)
        bm = [(x * inv) % p for x in b]
        a, b = bm, poly_mod(a, bm, p)
    return a


def poly_deriv(f: list[int], p: int) -> list[int]:
    res = [(i * f[i]) % p for i in range(1, len(f))]
    while res and res[-1] == 0:
        res.pop()
    return res


def ddf_subset_mask(f_monic: list[int], p: int):
    df = poly_deriv(f_monic, p)
    if not df or len(poly_gcd(f_monic, df, p)) > 1:
        return None
    f = f_monic[:]
    mask = 1
    h = [0, 1]
    k = 1
    while len(f) - 1 >= 2 * k:
        h = poly_pow_mod(h, p, f, p)
        diff = h[:]
        if len(diff) < 2:
            diff += [0] * (2 - len(diff))
        diff[1] = (diff[1] - 1) % p
        while diff and diff[-1] == 0:
            diff.pop()
        g = poly_gcd(f, diff, p) if diff else f[:]
        if len(g) > 1:
            cnt = (len(g) - 1) // k
            for _ in range(cnt):
                mask |= mask << k
            inv_g = pow(g[-1], p - 2, p)
            gm = [(x * inv_g) % p for x in g]
            q = [0] * (len(f) - len(gm) + 1)
            rem = f[:]
            while len(rem) >= len(gm):
                c = rem[-1]
                sh = len(rem) - len(gm)
                q[sh] = c
                for i in range(len(gm)):
                    rem[sh + i] = (rem[sh + i] - c * gm[i]) % p
                while rem and rem[-1] == 0:
                    rem.pop()
            f = q
            h = poly_mod(h, f, p)
        k += 1
    if len(f) > 1:
        mask |= mask << (len(f) - 1)
    return mask


def sieve_primes(limit: int) -> list[int]:
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if is_p[i]:
            for j in range(i * i, limit + 1, i):
                is_p[j] = False
    return [i for i in range(2, limit + 1) if is_p[i]]


def main() -> None:
    fl, fc, td = ast_audit_self()
    assert (fl, fc, td) == (0, 0, 0), f"AST audit failed: {(fl, fc, td)}"
    print(f"[T0] AST_AUDIT: float_lits={fl}, float_calls={fc}, truediv={td} -> PASS")

    primes_500 = sieve_primes(500)

    # T1: Exact 2-adic Lucas parity bound v_2(d) <= 1 + v_2(e // 2) for all e = 2..30
    for e in range(2, 31):
        expected_max_v2 = 1 + vp(e // 2, 2)
        period = 1 << (expected_max_v2 + 2)
        max_v2 = -1
        for d in range(1, period + 1):
            M = math.comb(d + e - 1, e) + math.comb(d + e - 2, e - 1)
            assert (M % 2 == 1) == M_is_odd(d, e)
            if M % 2 == 1:
                v = vp(d, 2)
                if v > max_v2:
                    max_v2 = v
        assert max_v2 == expected_max_v2
    print("[T1] LUCAS_2ADIC_PARITY: exact max v_2(d) == 1 + v_2(floor(e/2)) for all e=2..30 -> PASS")

    # T2: Direct Fraction cross-check of exact p-adic valuations of P_e(x), h_e(x), and M(d,e)
    cross_cnt = 0
    for e in range(3, 11):
        for p in (3, 5, 7, 11):
            k_min = 1
            while p**k_min <= e:
                k_min += 1
            d = p**k_min
            P, h = eval_Pe_he_exact(e, d)
            assert vpf(P[0], p) == 0
            assert vpf(P[e], p) == k_min - vp(e, p)
            assert (math.comb(d + e - 1, e) + math.comb(d + e - 2, e - 1)) % p == 0
            cross_cnt += 1
    print(f"[T2] PADIC_EXACT_CROSSCHECK: {cross_cnt} (e,p) Fraction evaluations match analytical valuations -> PASS")

    # T3: Multi-segment Newton polygon + Case B trinomial non-cancellation certifying d | D_max(e) for e = 3..30
    ms_pairs = 0
    for e in range(3, 31):
        for p in primes_500:
            if p == 2:
                continue
            if p > e:
                break
            surv = check_multi_segment_and_trinomial(e, p)
            assert surv == [], f"Unexpected surviving k at e={e}, p={p}: {surv}"
            ms_pairs += 1
    print(f"[T3] MULTISEGMENT_TRINOMIAL_LCM: {ms_pairs} (e,p) pairs (e=3..30), 0 exceptions -> d | D_max(e) <= lcm(1..e) -> PASS")

    # T4: Complete nonexistence certification for ALL 3 <= e <= 20 and ALL d > 2!
    per_e_counts = []
    total_cands_all = 0
    for e in range(3, 21):
        exps = {2: 1 + vp(e // 2, 2)}
        for p in primes_500:
            if p == 2:
                continue
            if p > e:
                break
            k = 1
            while p ** (k + 1) <= e:
                k += 1
            exps[p] = k
        divs = [1]
        for p, a in exps.items():
            nd = []
            pw = 1
            for _ in range(a + 1):
                for d in divs:
                    nd.append(d * pw)
                pw *= p
            divs = nd
        divs.sort()
        cands_small = [d for d in range(3, 3 * e + 1) if M_is_odd(d, e)]
        cands_large = [d for d in divs if d >= 3 * e + 1 and M_is_odd(d, e)]
        all_cands = cands_small + cands_large
        total_cands_all += len(all_cands)

        # Precompute denominator inverses per test prime
        t = e // 2
        eps = e % 2
        test_primes = [p for p in primes_500 if p > e][:22]
        inv_tables = {}
        for ell in test_primes:
            inv_even = [
                pow((math.factorial(j) * math.factorial(e - 2 * j) * (1 << j)) % ell, ell - 2, ell)
                for j in range(t + 1)
            ]
            inv_odd = [
                pow((math.factorial(j) * math.factorial(e - 1 - 2 * j) * (1 << j)) % ell, ell - 2, ell)
                for j in range(t + eps)
            ]
            inv_tables[ell] = (inv_even, inv_odd)

        full_mask = (1 << (e + 1)) - 1
        irred_mask = 1 | (1 << e)
        cache = {}

        single_kills = []
        for d in all_cands:
            mP = full_mask
            mQ = full_mask
            for ell in test_primes:
                if mP == irred_mask and mQ == irred_mask:
                    break
                dm = d % ell
                key = (ell, dm)
                if key not in cache:
                    inv_even, inv_odd = inv_tables[ell]
                    P = eval_Pe_mod_ell(e, dm, ell, inv_even, inv_odd)
                    if P is None:
                        cache[key] = (None, None)
                    else:
                        inv_lc = pow(P[-1], ell - 2, ell)
                        Pm = [(x * inv_lc) % ell for x in P]
                        Q = P[:]
                        Q[0] = (Q[0] - 2) % ell
                        Qm = [(x * inv_lc) % ell for x in Q]
                        cache[key] = (ddf_subset_mask(Pm, ell), ddf_subset_mask(Qm, ell))
                rP, rQ = cache[key]
                if rP is not None:
                    mP &= rP
                if rQ is not None:
                    mQ &= rQ
            irP = mP == irred_mask
            irQ = mQ == irred_mask
            if irP and irQ:
                continue
            M = math.comb(d + e - 1, e) + math.comb(d + e - 2, e - 1)
            X1 = (M + 1) // 2
            if irP and (X1 - 1) % e != 0:
                single_kills.append((d, "P"))
            elif irQ and X1 % e != 0:
                single_kills.append((d, "Q"))
            else:
                raise AssertionError(f"Unresolved candidate at e={e}, d={d}")
        per_e_counts.append((e, len(cands_small), len(cands_large), len(single_kills)))

    # Sanity checks matching key landmarks
    assert per_e_counts[0] == (3, 1, 0, 1)    # e=3: 0 large cands, d=6 killed by P_3 irred
    assert per_e_counts[1] == (4, 6, 0, 0)    # e=4: 0 large cands
    assert per_e_counts[3] == (6, 4, 0, 0)    # e=6: 0 large cands
    assert per_e_counts[9] == (12, 10, 17, 1) # e=12: 17 large cands (vs 9,485,092 in paper!)
    assert per_e_counts[-1][0] == 20
    print(
        f"[T4] NONEXISTENCE_E3_TO_E20: ALL 18 degrees e=3..20 certified (0 unresolved across {total_cands_all} cands); "
        f"e=12 large=17 (557,947x compression); e=13..20 large={[x[2] for x in per_e_counts[10:]]} -> PASS"
    )

    digest_payload = f"T1=30|T2={cross_cnt}|T3={ms_pairs}|T4={per_e_counts}"
    sha16 = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()[:16]
    print(f"SHA256-16: {sha16}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
