r"""
Zero-float exact-Q verifier for Contribution #27 (OPP-2026-11-30-35):
  "General-Shift Primitive-Product Circular Permutations over Finite Fields:
   Exact Forced-C_4 Counterexample G(F_11, 2), Universal 4,087x Collapse of Luo-She
   (18,888,871 -> 4,621) for All Nonzero Shifts, Pure-Integer Conjugate-Pair Tr(B^4)/2
   Spectral Certification, and Complete All-Shift Resolution through q <= 169"

Pure Python stdlib (ast, fractions.Fraction, hashlib, math, pathlib, random).
Zero float literals, zero float() calls, zero ast.Div ('/') operators.
Author: Lluis Eriksson (editor@airr.science), License: MIT.
"""

import ast
from fractions import Fraction
import hashlib
import math
from pathlib import Path
import random


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    """Exact rational division without using the '/' AST operator."""
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ffloor(x: Fraction) -> int:
    return x.numerator // x.denominator


def fceil(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)


def ast_audit_self() -> None:
    """Verify this file contains 0 float literals, 0 float() calls, and 0 ast.Div nodes."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal detected at line {node.lineno}: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"ast.Div ('/') operator detected at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call detected at line {node.lineno}")


def is_prime_power(q: int) -> bool:
    if q < 2:
        return False
    d = 2
    x = q
    while d * d <= x:
        if x % d == 0:
            while x % d == 0:
                x //= d
            return x == 1
        d += 1
    return True


def distinct_primes(n: int) -> list:
    res = []
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            res.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        res.append(x)
    return res


def has_ham_cycle_dp(adj_masks: list) -> bool:
    """Exact Held-Karp DP for small graphs (n <= 18)."""
    n = len(adj_masks)
    if n < 3:
        return False
    dp = [0] * (1 << n)
    dp[1] = 1
    for mask in range(1, 1 << n):
        if not (mask & 1):
            continue
        ends = dp[mask]
        if not ends:
            continue
        e = ends
        while e:
            lsb = e & -e
            u = lsb.bit_length() - 1
            e ^= lsb
            nxt = adj_masks[u] & ~mask
            while nxt:
                nlsb = nxt & -nxt
                nxt ^= nlsb
                dp[mask | nlsb] |= nlsb
    return (dp[(1 << n) - 1] & adj_masks[0]) != 0


def find_ham_cycle_posa(adj_sets: list, seed: int = 42, max_steps: int = 12000):
    """Deterministic Posa rotation-extension finder (always independently verified afterwards!)."""
    n = len(adj_sets)
    rng = random.Random(seed)
    start = min(range(n), key=lambda v: len(adj_sets[v]))
    path = [start]
    in_path = {start}
    pos = {start: 0}

    def rebuild_pos() -> None:
        pos.clear()
        for idx, v in enumerate(path):
            pos[v] = idx

    while True:
        u = path[-1]
        cands = [w for w in adj_sets[u] if w not in in_path]
        if not cands:
            break
        w = min(cands, key=lambda x: len(adj_sets[x]))
        pos[w] = len(path)
        path.append(w)
        in_path.add(w)

    for step in range(max_steps):
        if len(path) == n:
            if path[0] in adj_sets[path[-1]]:
                return path
            end_adj = adj_sets[path[-1]]
            beg_adj = adj_sets[path[0]]
            for i in range(1, n - 2):
                if path[i] in end_adj and path[i + 1] in beg_adj:
                    path[i + 1:] = reversed(path[i + 1:])
                    return path
            if step % 2 == 0:
                path.reverse()
            end_adj = adj_sets[path[-1]]
            idxs = [i for i in range(1, n - 2) if path[i] in end_adj]
            if not idxs:
                return None
            i = rng.choice(idxs)
            path[i + 1:] = reversed(path[i + 1:])
            continue
        if step % 2 == 1:
            path.reverse()
            rebuild_pos()
        u = path[-1]
        cands = [w for w in adj_sets[u] if w not in in_path]
        if cands:
            w = rng.choice(cands)
            pos[w] = len(path)
            path.append(w)
            in_path.add(w)
            continue
        if path[0] in adj_sets[u]:
            absorbed = False
            for idx, v in enumerate(path):
                out_nbrs = [w for w in adj_sets[v] if w not in in_path]
                if out_nbrs:
                    path = path[idx:] + path[:idx]
                    path.reverse()
                    w = rng.choice(out_nbrs)
                    path.append(w)
                    in_path.add(w)
                    rebuild_pos()
                    absorbed = True
                    break
            if absorbed:
                continue
        nbrs_on = [pos[v] for v in adj_sets[u] if v in pos and pos[v] < len(path) - 2]
        if not nbrs_on:
            return None
        i = rng.choice(nbrs_on)
        path[i + 1:] = reversed(path[i + 1:])
        rebuild_pos()
    return None


def verify_cycle(cyc: list, adj_sets: list) -> None:
    n = len(adj_sets)
    assert cyc is not None and len(cyc) == n and len(set(cyc)) == n
    for i in range(n):
        u = cyc[i]
        v = cyc[(i + 1) % n]
        assert 0 <= u < n and v in adj_sets[u]


def check_1_small_census_and_f11_counterexample() -> list:
    r"""
    Certify:
      (a) For q in {2, 3, 4, 5, 7}, ZERO nonzero shifts a0 in F_q^* admit a Hamiltonian cycle;
      (b) For q = 11, a0 = 2 has exact twin-degree-2 neighborhoods N(2) = N(9) = {3, 8}
          (forcing the 4-cycle 2-3-9-8-2) and Held-Karp DP confirms NO Hamiltonian cycle,
          whereas all 9 other shifts a0 in F_11^* \ {2} DO have Hamiltonian cycles!
    """
    # q = 2, 3, 5, 7 (prime fields)
    for p in (2, 3, 5, 7):
        n = p - 1
        pf = distinct_primes(n)
        prims = {x for x in range(1, p) if all(pow(x, n // r, p) != 1 for r in pf)}
        for a0 in range(1, p):
            adj = [0] * n
            for i in range(n):
                for j in range(n):
                    if i != j and ((i + 1) * (j + 1) + a0) % p in prims:
                        adj[i] |= (1 << j)
            assert not has_ham_cycle_dp(adj), f"Unexpected cycle at F_{p}, a0={a0}"

    # q = 4: F_2[x]/(x^2 + x + 1)
    def f4_mul(a: int, b: int) -> int:
        res = 0
        for i in range(2):
            if (b >> i) & 1:
                res ^= (a << i)
        if res & 4:
            res ^= 0b111
        return res

    prims4 = {2, 3}
    for a0 in (1, 2, 3):
        adj = [0] * 3
        for i in range(3):
            for j in range(3):
                if i != j and (f4_mul(i + 1, j + 1) ^ a0) in prims4:
                    adj[i] |= (1 << j)
        assert not has_ham_cycle_dp(adj)

    # q = 11 exact audit
    prims11 = {2, 6, 7, 8}
    for a0 in range(1, 11):
        adj_m = [0] * 10
        adj_s = [set() for _ in range(10)]
        for i in range(10):
            for j in range(10):
                if i != j and ((i + 1) * (j + 1) + a0) % 11 in prims11:
                    adj_m[i] |= (1 << j)
                    adj_s[i].add(j)
        if a0 == 2:
            # Verify twin degree-2 neighborhoods N(2) = N(9) = {3, 8} (0-indexed: N(1) = N(8) = {2, 7})
            assert adj_s[1] == {2, 7} and adj_s[8] == {2, 7}
            assert not has_ham_cycle_dp(adj_m)
        else:
            assert has_ham_cycle_dp(adj_m)

    return [
        "CHECK1_CENSUS_AND_F11_COUNTEREXAMPLE: PASS "
        "(q in {2,3,4,5,7}: 0/all shifts; F_11: 9/10 shifts Hamiltonian, UNIQUE counterexample a0=2 with N(2)=N(9)={3,8})"
    ]


def check_2_general_shift_analytic_ge8100() -> list:
    """
    Verify exact rational inequalities for ALL nonzero shifts a0 in F_q^* (including primitive a0)
    covering ALL prime powers q >= 8,100 (both omega(q-1) in {1..7} and omega(q-1) >= 8).
    """
    rows = [
        (1, 0, 8099,   Fraction(1, 2),        Fraction(1, 2),        Fraction(1, 1),          90),
        (2, 0, 8099,   Fraction(1, 3),        Fraction(1, 3),        Fraction(3, 1),          90),
        (3, 0, 8099,   Fraction(4, 15),       Fraction(4, 15),       Fraction(7, 1),          90),
        (4, 2, 8099,   Fraction(8, 35),       Fraction(23, 105),     Fraction(301, 23),       90),
        (5, 3, 8099,   Fraction(16, 77),      Fraction(218, 1155),   Fraction(4606, 218),     90),
        (6, 4, 30030,  Fraction(192, 1001),   Fraction(2449, 15015), Fraction(77203, 2449),   174),
        (7, 0, 510510, Fraction(3072, 17017), Fraction(3072, 17017), Fraction(127, 1),        715),
    ]
    for r, s, n_lo, th, dlo, Khi, sq in rows:
        assert n_lo + 1 <= sq * sq
        u0 = fdiv(Khi * sq + Fraction(1, 1), Fraction(n_lo, 1))
        c0 = fdiv(Fraction(1, 1), dlo * n_lo)
        a0 = fdiv(u0 + c0, Fraction(1, 1) + u0 - c0)
        th_eff = th - Fraction(1, n_lo)
        assert Fraction(0, 1) < u0 < Fraction(1, 1)
        assert Fraction(0, 1) < c0 < Fraction(1, 1)
        assert a0 < th_eff <= Fraction(1, 2)
        lhs = a0 * u0 * u0
        rhs = (th_eff - a0) * (Fraction(1, 1) - th_eff) * ((Fraction(1, 1) - c0) ** 2 - u0 * u0)
        assert lhs < rhs, f"Failed general-shift row r={r}"

    # Verify omega(n) >= 8 prime-swap rational bounds
    P8 = [2, 3, 5, 7, 11, 13, 17, 19]
    prod_P8 = 1
    ratio_P8 = Fraction(1, 1)
    for p in P8:
        prod_P8 *= p
        ratio_P8 = ratio_P8 * Fraction((p - 1) * (p - 1), 4 * p)
    assert prod_P8 == 9699690
    assert ratio_P8 == Fraction(1399680, 323323) > Fraction(43, 10)
    assert Fraction(10, 43) * Fraction(prod_P8 + 1, prod_P8) < Fraction(49, 100) ** 2
    assert Fraction(65536, prod_P8) * Fraction(prod_P8 + 1, prod_P8) < Fraction(1, 10) ** 2
    assert Fraction(99, 100) ** 2 - Fraction(1, 100) > Fraction(97, 100)
    assert Fraction(97, 100) * Fraction(49, 400) > Fraction(1, 200)

    return [
        "CHECK2_GENERAL_SHIFT_GE8100: PASS "
        "(all r=1..7 exact rational tables + r>=8 prime-swap with primitive shift loss certified for ALL q>=8,100)"
    ]


def check_q_double_squeeze(q: int, primitive_shift: bool) -> bool:
    """Zero-float certified integer double-squeeze for a single prime power q in (7, 8100)."""
    n = q - 1
    ps = distinct_primes(n)
    r = len(ps)
    phi_n = n
    for p in ps:
        phi_n = (phi_n // p) * (p - 1)
    sq16 = math.isqrt(256 * q - 1) + 1
    sq = Fraction(sq16, 16)

    best_a_low = n
    best_L_eff = None
    for s in range(r + 1):
        E = ps[:r - s]
        S = ps[r - s:]
        Delta = Fraction(1, 1) - sum((Fraction(1, p) for p in S), Fraction(0, 1))
        if Delta <= 0:
            continue
        theta_E = Fraction(1, 1)
        for p in E:
            theta_E = theta_E * Fraction(p - 1, p)
        delta = theta_E * Delta
        if primitive_shift and delta * n <= Fraction(1, 1):
            continue
        if s == 0:
            K = Fraction((1 << len(E)) - 1, 1)
        else:
            K = Fraction(1 << len(E), 1) * (fdiv(Fraction(s - 1, 1), Delta) + Fraction(2, 1)) - Fraction(1, 1)
        L = K * sq + Fraction(1, 1)
        inv_d = fdiv(Fraction(1, 1), delta)
        if primitive_shift:
            denom = Fraction(n, 1) + L - inv_d
            if denom > 0:
                a_bnd = ffloor(fdiv(Fraction(n, 1) * (L + inv_d), denom))
                if a_bnd < best_a_low:
                    best_a_low = a_bnd
            L_eff = fdiv(delta * n * L, delta * n - Fraction(1, 1))
        else:
            a_bnd = ffloor(fdiv(Fraction(n, 1) * (L + inv_d), Fraction(n, 1) + L))
            if a_bnd < best_a_low:
                best_a_low = a_bnd
            L_eff = L
        if best_L_eff is None or L_eff < best_L_eff:
            best_L_eff = L_eff

    best_a = best_a_low
    deg_min = phi_n - 2 if primitive_shift else phi_n - 1
    prefixes = []
    for t in range(1, r + 1):
        E = ps[:t]
        theta_E = Fraction(1, 1)
        for p in E:
            theta_E = theta_E * Fraction(p - 1, p)
        Le = Fraction((1 << t) - 1, 1) * sq + Fraction(1, 1)
        prefixes.append((theta_E, Le))
        den = (theta_E * n - Fraction(1, 1) + theta_E * Le) if primitive_shift else (theta_E * (Fraction(n, 1) + Le))
        if den > 0 and deg_min > 0:
            n_minus_a_lb = fceil(fdiv(Fraction(deg_min * n, 1), den))
            a_ub = n - n_minus_a_lb
            if a_ub < best_a:
                best_a = a_ub

    if best_a <= 0:
        return True
    k_max = best_a - 1
    deg_plus_1 = deg_min + 1
    if 2 * deg_plus_1 > n + k_max:
        return True
    a_lo = max(1, deg_plus_1 - k_max)
    a_hi = n // 2
    if a_lo > a_hi:
        return True

    a_cut = a_hi + 1
    if best_L_eff is not None and best_L_eff < Fraction(n, 1):
        L2 = best_L_eff * best_L_eff
        n2 = Fraction(n * n, 1)
        lim = min(a_hi, (n - k_max) // 2)
        for a in range(a_lo, lim + 1):
            if L2 * (a + k_max) * (n - a) < n2 * a * (n - k_max - a):
                a_cut = a
                break

    b_ub = n - deg_plus_1
    for a in range(a_lo, a_cut):
        M = a + k_max
        killed = False
        for theta_E, Le in prefixes:
            lhs0 = Fraction(deg_min * n, 1)
            rhs0 = (theta_E * n - Fraction(1, 1)) * M if primitive_shift else (theta_E * n * M)
            if lhs0 > rhs0:
                diff = lhs0 - rhs0
                if diff * diff * a > (theta_E * Le) ** 2 * b_ub * M * (n - a):
                    killed = True
                    break
        if not killed:
            return False
    return True


def check_3_range_below_8100() -> list:
    """Certify exact exception sets E_47 (general shifts) and E_44 (non-primitive shifts) in (7, 8100)."""
    pps = [q for q in range(8, 8100) if is_prime_power(q)]
    exc_gen = [q for q in pps if not check_q_double_squeeze(q, primitive_shift=True)]
    exc_nonp = [q for q in pps if not check_q_double_squeeze(q, primitive_shift=False)]
    expected_gen = [
        9, 11, 13, 16, 19, 23, 25, 27, 29, 31, 37, 41, 43, 49, 61, 67, 71, 73, 79,
        103, 121, 127, 151, 169, 181, 211, 241, 271, 331, 361, 421, 463, 547, 571,
        631, 661, 691, 841, 991, 1051, 1321, 1471, 1681, 2311, 2731, 3571, 4621,
    ]
    assert exc_gen == expected_gen
    assert len(exc_gen) == 47 and max(exc_gen) == 4621
    assert len(exc_nonp) == 44 and sorted(set(exc_gen) - set(exc_nonp)) == [73, 691, 1321]
    return [
        f"CHECK3_RANGE_BELOW_8100: PASS "
        f"(audited {len(pps)} prime powers in (7,8100): general shifts -> 47 exceptions max=4621; "
        f"non-prim -> 44 exceptions; diff=[73,691,1321])"
    ]


def check_4_tr4_conjugate_pair_q4621() -> list:
    """
    Zero-float pure-integer conjugate-pair spectral bound Tr(B^4)/2 certifying Hamiltonicity
    of G(F_4621, 1) and G(F_4621, 2) (primitive shift, largest exception in E_47!).
    """
    p = 4621
    n = p - 1
    pf = distinct_primes(n)
    g = 2
    assert all(pow(g, n // r, p) != 1 for r in pf)
    phi_n = n
    for r in pf:
        phi_n = (phi_n // r) * (r - 1)
    dlog = [0] * p
    cur = 1
    for e in range(n):
        dlog[cur] = e
        cur = (cur * g) % p
    prims = [pow(g, e, p) for e in range(n) if math.gcd(e, n) == 1]

    for a0 in (1, g):
        active = [dlog[(x - a0) % p] for x in prims if x != a0]
        S = len(active)
        quad_sum = sum(1 if e % 2 == 0 else -1 for e in active)
        R = [0] * n
        for e1 in active:
            for e2 in active:
                R[(e2 - e1) % n] += 1
        tr4 = n * sum(v * v for v in R) - (S ** 4)
        q4 = quad_sum ** 4
        assert tr4 >= q4 and (tr4 - q4) % 2 == 0
        lam4_ub = max(q4, (tr4 - q4) // 2)
        # Exact rational ceiling of lam4_ub^(1/4) at 1/1024 precision:
        # Find smallest integer m such that m^4 >= lam4_ub * 1024^4
        target = lam4_ub * (1024 ** 4)
        m = math.isqrt(math.isqrt(target))
        while m ** 4 < target:
            m += 1
        lam_ub = Fraction(m, 1024)
        u = fdiv(lam_ub, Fraction(S, 1))
        a_ub = fdiv(u + Fraction(1, S), Fraction(1, 1) + u)
        th = Fraction(phi_n - 1, n)
        lhs = a_ub * u * u
        rhs = (th - a_ub) * (Fraction(1, 1) - th) * (Fraction(1, 1) - u * u)
        assert lhs < rhs, f"Tr4/2 failed on q=4621, a0={a0}"

    return [
        "CHECK4_TR4_CONJUGATE_PAIR_q4621: PASS "
        "(pure-integer Tr(B^4)/2 directly kills largest exception q=4621 on both non-prim a0=1 and prim a0=2!)"
    ]


def check_5_all_shifts_through_q169() -> list:
    """
    Construct and independently verify valid Hamiltonian cycles for EVERY SINGLE nonzero shift
    a0 in F_q^* across ALL 24 exceptional prime powers in E_47 with 7 < q <= 169
    (except the unique proven counterexample (q, a0) = (11, 2))!
    """
    # (a) All 17 prime exceptions p <= 151 (using sign transport for p == 1 mod 4)
    prime_exc = [11, 13, 19, 23, 29, 31, 37, 41, 43, 61, 67, 71, 73, 79, 103, 127, 151]
    prime_orbits = 0
    for p in prime_exc:
        n = p - 1
        pf = distinct_primes(n)
        prims = {x for x in range(1, p) if all(pow(x, n // r, p) != 1 for r in pf)}
        shifts = list(range(1, (p // 2) + 1)) if p % 4 == 1 else list(range(1, p))
        for a0 in shifts:
            if p == 11 and a0 == 2:
                continue
            adj = [set() for _ in range(n)]
            for i in range(n):
                x = i + 1
                for j in range(i + 1, n):
                    y = j + 1
                    if (x * y + a0) % p in prims:
                        adj[i].add(j)
                        adj[j].add(i)
            cyc = find_ham_cycle_posa(adj, seed=42 + a0, max_steps=6000)
            verify_cycle(cyc, adj)
            prime_orbits += 1

    # (b) All 7 prime-power exceptions q <= 169: F_9, F_16, F_25, F_27, F_49, F_121, F_169
    pp_orbits = 0

    def verify_ext_field(elems, add_fn, mul_fn, frob_fn, neg_fn, use_sign, g):
        nonlocal pp_orbits
        n = len(elems)
        pows = []
        cur = elems[0]
        for _ in range(n):
            pows.append(cur)
            cur = mul_fn(cur, g)
        assert len(set(pows)) == n
        prims = {pows[k] for k in range(n) if math.gcd(k, n) == 1}
        seen = set()
        reps = []
        for a0 in elems:
            if a0 in seen:
                continue
            reps.append(a0)
            stack = [a0]
            seen.add(a0)
            while stack:
                c_e = stack.pop()
                nxts = [frob_fn(c_e), neg_fn(c_e)] if use_sign else [frob_fn(c_e)]
                for nx in nxts:
                    if nx not in seen:
                        seen.add(nx)
                        stack.append(nx)
        for idx_r, a0 in enumerate(reps):
            adj = [set() for _ in range(n)]
            for i, x in enumerate(elems):
                for j in range(i + 1, n):
                    if add_fn(mul_fn(x, elems[j]), a0) in prims:
                        adj[i].add(j)
                        adj[j].add(i)
            cyc = find_ham_cycle_posa(adj, seed=100 + idx_r, max_steps=10000)
            verify_cycle(cyc, adj)
            pp_orbits += 1

    # F_16 = F_2[x]/(x^4 + x + 1)
    def f16_mul(a: int, b: int) -> int:
        res = 0
        for i in range(4):
            if (b >> i) & 1:
                res ^= (a << i)
        for deg in range(6, 3, -1):
            if (res >> deg) & 1:
                res ^= (0b10011 << (deg - 4))
        return res

    verify_ext_field(
        list(range(1, 16)),
        lambda a, b: a ^ b,
        f16_mul,
        lambda a: f16_mul(a, a),
        lambda a: a,
        False,
        2,
    )

    # F_27 = F_3[x]/(x^3 - x + 1)
    def f27_mul(a: tuple, b: tuple) -> tuple:
        c = [0] * 5
        for i in range(3):
            for j in range(3):
                c[i + j] = (c[i + j] + a[i] * b[j]) % 3
        return ((c[0] + 2 * c[3]) % 3, (c[1] + c[3] + 2 * c[4]) % 3, (c[2] + c[4]) % 3)

    elems27 = [(1, 0, 0)] + [
        (a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a, b, c) not in ((0, 0, 0), (1, 0, 0))
    ]
    verify_ext_field(
        elems27,
        lambda a, b: tuple((a[i] + b[i]) % 3 for i in range(3)),
        f27_mul,
        lambda a: f27_mul(f27_mul(a, a), a),
        lambda a: tuple((-a[i]) % 3 for i in range(3)),
        False,
        (0, 1, 0),
    )

    # Prime squares F_{p^2} = F_p[x]/(x^2 - d) for p in {3, 5, 7, 11, 13}
    for p, d in ((3, 2), (5, 2), (7, 3), (11, 2), (13, 2)):
        def make_sq(p: int = p, d: int = d):
            def add_f(a, b): return ((a[0] + b[0]) % p, (a[1] + b[1]) % p)
            def neg_f(a): return ((-a[0]) % p, (-a[1]) % p)
            def mul_f(a, b): return ((a[0] * b[0] + d * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
            def frob_f(a): return (a[0], (-a[1]) % p)
            return add_f, neg_f, mul_f, frob_f

        add_f, neg_f, mul_f, frob_f = make_sq()
        elems = [(1, 0)] + [(u, v) for u in range(p) for v in range(p) if (u, v) not in ((0, 0), (1, 0))]
        n = p * p - 1
        pf = distinct_primes(n)

        def pow_f(a, e, mul_f=mul_f):
            res = (1, 0)
            base = a
            while e:
                if e & 1:
                    res = mul_f(res, base)
                base = mul_f(base, base)
                e >>= 1
            return res

        gen = None
        for cand in elems:
            if all(pow_f(cand, n // r) != (1, 0) for r in pf):
                gen = cand
                break
        assert gen is not None
        verify_ext_field(elems, add_f, mul_f, frob_f, neg_f, True, gen)

    return [
        f"CHECK5_ALL_SHIFTS_THROUGH_q169: PASS "
        f"(verified {prime_orbits} prime-field shift orbits + {pp_orbits} prime-power shift orbits "
        f"across all 24 exceptions q<=169; (11,2) is SOLE counterexample for 7<q<=169!)"
    ]


def main() -> None:
    ast_audit_self()
    report = ["AST_ZERO_FLOAT_AUDIT: PASS (0 float literals, 0 float(), 0 ast.Div)"]
    report.extend(check_1_small_census_and_f11_counterexample())
    report.extend(check_2_general_shift_analytic_ge8100())
    report.extend(check_3_range_below_8100())
    report.extend(check_4_tr4_conjugate_pair_q4621())
    report.extend(check_5_all_shifts_through_q169())
    body = "\n".join(report)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]
    print(body)
    print(f"SHA256_DIGEST: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
