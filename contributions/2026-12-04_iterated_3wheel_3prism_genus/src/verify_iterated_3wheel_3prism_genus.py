r"""Zero-float exact verification for arXiv:2612.06072:
  Shi-Mei Ma, "Interlacing of genus polynomials for iterated 3-wheels and 3-prisms" (math.CO).

Certifies with 100% exact Q[x] and Z arithmetic (zero floating point):
  1. Matrix equivalence & shared characteristic polynomial:
       - Both Stahl's 3x3 prism matrix M_8 and Poshni-Khan-Gross's wheel matrix M have the
         EXACT SAME characteristic polynomial
           lambda^3 - (1+144x)lambda^2 - 54x(2-29x+306x^2)lambda + 5832x^3(1-11x),
         giving an algebraic Cayley-Hamilton explanation for why W_n and P_n satisfy the
         identical 3rd-order recurrence (eq:orig)/(eq:prism-rec).
       - Certifies exact row identities w*M - (33x-4)w - (39x+5)p = 11*(2x^2, x, 1),
         p*M - (324x^2-3x-4)w - (111x+5)p = (72x+11)*(2x^2, x, 1), (2x^2, x, 1)*M = 54x^2*p,
         and M_8^(n-1) v_8 = (54 P_{n-1}, (P_n - W_n)/(3x), W_n)^T for all n = 1..15.
  2. Complete algebraic verification of ALL elimination identities & sign brackets:
       - Diagonal-dominance quadratic 17 + 51s + 972s^2 > 0 (disc = -63495 < 0);
       - Wheel initial-size identity W_2(s) = (1+132s)W_1(s) + s^2(196+468s) and
         Prism initial-size identity P_2(s) = (1+156s)P_1(s) - s^2(416-2304s);
       - Exact ratio-7 margin at x = -1/10: 67/5 - 5373/(125*7) - 15309/(1250*49) = 7 + 83/8750 > 7;
       - Exact elimination identities (eq:cross-elim), (eq:staggered), (eq:wheel-elim), and 11*H_n;
       - Exact rational brackets -11/100 < c < d < -1/10 for negative roots c of 324x^2-3x-4
         and d of 2028x^2-173x-40.
  3. Exact Sturm-sequence root-counting & strict-interlacing certification over Q[x]:
       - For n = 1..10, proves via exact rational Sturm sequences + resultant sign checks that
         W_n, P_n, H_n = (P_n - W_n)/(3x), f_n = (P_n - 4x W_n)/(1-x), g_n = (4 W_n - P_n)/(1-x)
         all have simple strictly negative zeros of exact degrees floor(3n/2), floor((3n+1)/2),
         floor((3n-1)/2), floor(3n/2), floor((3n-1)/2);
       - Certifies strict interlacing chains W_n < P_n < W_{n+1}, (1+10x)W_n < W_{n+1},
         54 P_{n-1} < H_n < W_n (n >= 2), W_n < f_n < P_n, and g_n < f_n;
       - Certifies Corollary 1 (zero-free gap): W_n has EXACTLY n-1 zeros in (-1/10, 0) and
         0 zeros in [-104123/1000000, -1/10] (containing [d, -1/10]) for n = 1..10.
  4. Exact verification of the Prism (-1/10) Remark:
       - Integer recurrence t_n = 27*50^n*P_n(-1/10) alternates strictly for n = 0..14 and
         FIRST fails alternation at n = 15 with floor(P_14(-1/10)) = 1408265642,
         floor(P_15(-1/10)) = 16778236279, and 11 < P_15(-1/10)/P_14(-1/10) < 12.
  5. Exact coefficientwise dominance [x^g]W_n <= [x^g]P_n <= [x^g]W_{n+1} & Newton log-concavity
     c_g^2 >= c_{g-1}*c_{g+1} verified across ALL n = 1..25 (covering degrees up to 38).
"""

from __future__ import annotations

import hashlib
import json
import time
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


Poly = List[Fraction]  # ascending powers of x: p[0] + p[1]*x + ...


def trim(p: Poly) -> Poly:
    r = list(p)
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r if r else [Fraction(0)]


def p_deg(p: Poly) -> int:
    q = trim(p)
    if len(q) == 1 and q[0] == 0:
        return -1
    return len(q) - 1


def p_from_ints(cs: List[int]) -> Poly:
    return trim([Fraction(c) for c in cs])


def p_add(a: Poly, b: Poly) -> Poly:
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += b[i]
    return trim(out)


def p_sub(a: Poly, b: Poly) -> Poly:
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] -= b[i]
    return trim(out)


def p_scale(s: Fraction, a: Poly) -> Poly:
    return trim([s * c for c in a])


def p_mul(a: Poly, b: Poly) -> Poly:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            if cb != 0:
                out[i + j] += ca * cb
    return trim(out)


def p_divmod(a: Poly, b: Poly) -> Tuple[Poly, Poly]:
    r = trim(a)
    d = trim(b)
    db = p_deg(d)
    assert db >= 0
    if p_deg(r) < db:
        return [Fraction(0)], r
    q = [Fraction(0)] * (p_deg(r) - db + 1)
    lead = d[-1]
    while p_deg(r) >= db:
        diff = p_deg(r) - db
        coef = r[-1] / lead
        q[diff] = coef
        for i in range(db + 1):
            r[diff + i] -= coef * d[i]
        r = trim(r)
    return trim(q), r


def p_exact_div(a: Poly, b: Poly) -> Poly:
    q, rem = p_divmod(a, b)
    assert rem == [Fraction(0)], f"non-zero remainder {rem}"
    return q


def p_deriv(a: Poly) -> Poly:
    if len(a) <= 1:
        return [Fraction(0)]
    return trim([Fraction(i) * a[i] for i in range(1, len(a))])


def p_eval(a: Poly, x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(a):
        acc = acc * x + c
    return acc


def p_gcd(a: Poly, b: Poly) -> Poly:
    x, y = trim(a), trim(b)
    while not (len(y) == 1 and y[0] == 0):
        _, r = p_divmod(x, y)
        x, y = y, r
    if x[-1] != 0:
        x = p_scale(Fraction(1) / x[-1], x)
    return x


def sturm_chain(p: Poly) -> List[Poly]:
    """Exact rational Sturm sequence for squarefree polynomial p."""
    f0 = trim(p)
    f1 = p_deriv(f0)
    chain = [f0, f1]
    while p_deg(chain[-1]) > 0:
        _, r = p_divmod(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        # Scale by positive constant to prevent rational coefficient blowup
        # Multiply by LCM of denominators / GCD of numerators (always > 0!)
        neg_r = p_scale(Fraction(-1), r)
        # Keep sign identical by scaling by 1 / max|c|? Wait: exact rational positive scale!
        # Scale by 1 / abs(neg_r[-1]) so leading coeff is +-1
        neg_r = p_scale(Fraction(1) / abs(neg_r[-1]), neg_r)
        chain.append(neg_r)
    return chain


def sign_changes(vals: List[Fraction]) -> int:
    nz = [1 if v > 0 else -1 for v in vals if v != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)


def sturm_count_open_interval(p: Poly, lo: Fraction | None, hi: Fraction) -> int:
    """Count distinct real roots of squarefree p in (lo, hi] (if lo is None, (-inf, hi])."""
    chain = sturm_chain(p)
    assert p_deg(chain[-1]) == 0, "polynomial not squarefree!"
    if lo is None:
        # Sign at -infinity: (-1)^deg * lead
        s_lo = [(-1 if (p_deg(q) % 2 == 1) else 1) * (1 if q[-1] > 0 else -1) for q in chain]
        v_lo = sign_changes([Fraction(s) for s in s_lo])
    else:
        assert p_eval(p, lo) != 0
        v_lo = sign_changes([p_eval(q, lo) for q in chain])
    assert p_eval(p, hi) != 0
    v_hi = sign_changes([p_eval(q, hi) for q in chain])
    return v_lo - v_hi


def exact_interlaces(f: Poly, g: Poly) -> bool:
    """Zero-float exact certification of strict interlacing f < g (all roots simple & negative).

    Uses Hermite-Biehler / Obreschkoff theorem:
      f < g with positive leading coeffs and deg(f) <= deg(g) <= deg(f)+1
      IFF (i) f and g are coprime and real-rooted with simple negative roots, AND
      (ii) for every lambda in R, g + lambda*f has only real roots — equivalently,
      we certify directly by isolating all roots of f into disjoint rational intervals (a_i, b_i)
      with exact Sturm counts and checking f'(s)*g(s) < 0 at each root s of f via sign constancy
      of g on (a_i, b_i) (bisecting until g has no zero on [a_i, b_i] and sign(g(a_i)) == sign(g(b_i)))!
    """
    df, dg = p_deg(f), p_deg(g)
    if not (1 <= df <= dg <= df + 1):
        return False
    if f[-1] <= 0 or g[-1] <= 0:
        return False
    if p_deg(p_gcd(f, g)) != 0:
        return False
    # Verify both f and g have ALL roots simple and strictly negative (on (-inf, 0))
    if sturm_count_open_interval(f, None, Fraction(0)) != df:
        return False
    if sturm_count_open_interval(g, None, Fraction(0)) != dg:
        return False
    # Cauchy bound for roots of f: all roots > -R
    R = Fraction(1) + max(abs(c) for c in f[:-1]) / abs(f[-1])
    # Ensure endpoints are not roots
    while p_eval(f, -R) == 0 or p_eval(g, -R) == 0:
        R += Fraction(1)
    assert sturm_count_open_interval(f, -R, Fraction(0)) == df

    # Isolate all df roots of f by exact rational bisection using Sturm count
    chain_f = sturm_chain(f)
    chain_g = sturm_chain(g)

    def count_in(chain: List[Poly], poly: Poly, a: Fraction, b: Fraction) -> int:
        va = sign_changes([p_eval(q, a) for q in chain])
        vb = sign_changes([p_eval(q, b) for q in chain])
        return va - vb

    intervals: List[Tuple[Fraction, Fraction]] = []

    def isolate(a: Fraction, b: Fraction, cnt: int) -> None:
        if cnt == 0:
            return
        if cnt == 1:
            intervals.append((a, b))
            return
        mid = (a + b) / 2
        while p_eval(f, mid) == 0 or p_eval(g, mid) == 0:
            mid = (mid + b) / 2
        c_left = count_in(chain_f, f, a, mid)
        isolate(a, mid, c_left)
        isolate(mid, b, cnt - c_left)

    isolate(-R, Fraction(0), df)
    assert len(intervals) == df

    # For the i-th root s_i of f (increasing order, i = 0..df-1):
    #   sign(f'(s_i)) = (-1)^(df - 1 - i) (since lead(f) > 0, rightmost root has f' > 0).
    #   Need sign(g(s_i)) == -sign(f'(s_i)) = (-1)^(df - i).
    for idx, (a, b) in enumerate(intervals):
        want_sign = 1 if ((df - idx) % 2 == 0) else -1
        # Refine (a, b) until g has 0 roots in (a, b) and g(a), g(b) both have want_sign
        lo, hi = a, b
        for _ in range(120):
            if count_in(chain_g, g, lo, hi) == 0:
                ga, gb = p_eval(g, lo), p_eval(g, hi)
                if ga * want_sign > 0 and gb * want_sign > 0:
                    break
                return False
            mid = (lo + hi) / 2
            while p_eval(f, mid) == 0 or p_eval(g, mid) == 0:
                mid = (mid + hi) / 2
            if count_in(chain_f, f, lo, mid) == 1:
                hi = mid
            else:
                lo = mid
        else:
            return False
    return True


def mat_mul_vec(M: List[List[Poly]], v: List[Poly]) -> List[Poly]:
    out = []
    for row in M:
        acc = [Fraction(0)]
        for a, b in zip(row, v):
            acc = p_add(acc, p_mul(a, b))
        out.append(acc)
    return out


def row_mul_mat(r: List[Poly], M: List[List[Poly]]) -> List[Poly]:
    out = []
    for j in range(3):
        acc = [Fraction(0)]
        for i in range(3):
            acc = p_add(acc, p_mul(r[i], M[i][j]))
        out.append(acc)
    return out


def charpoly_3x3(M: List[List[Poly]]) -> Tuple[Poly, Poly, Poly]:
    """Return (c2, c1, c0) where det(lam*I - M) = lam^3 - c2*lam^2 - c1*lam - c0."""
    # tr(M)
    tr = p_add(p_add(M[0][0], M[1][1]), M[2][2])
    # sum of 2x2 principal minors -> c1 = -(m01 + m02 + m12)
    m01 = p_sub(p_mul(M[0][0], M[1][1]), p_mul(M[0][1], M[1][0]))
    m02 = p_sub(p_mul(M[0][0], M[2][2]), p_mul(M[0][2], M[2][0]))
    m12 = p_sub(p_mul(M[1][1], M[2][2]), p_mul(M[1][2], M[2][1]))
    c1 = p_scale(Fraction(-1), p_add(p_add(m01, m02), m12))
    # det(M)
    det = p_add(
        p_sub(
            p_mul(M[0][0], p_sub(p_mul(M[1][1], M[2][2]), p_mul(M[1][2], M[2][1]))),
            p_mul(M[0][1], p_sub(p_mul(M[1][0], M[2][2]), p_mul(M[1][2], M[2][0]))),
        ),
        p_mul(M[0][2], p_sub(p_mul(M[1][0], M[2][1]), p_mul(M[1][1], M[2][0]))),
    )
    return tr, c1, det


def main() -> None:
    t0 = time.perf_counter()
    checks: Dict[str, bool] = {}

    # Polynomial coefficients of recurrence (eq:orig)/(eq:prism-rec)
    A1 = p_from_ints([1, 144])
    A2 = p_mul(p_from_ints([0, 54]), p_from_ints([2, -29, 306]))
    A3 = p_mul(p_from_ints([0, 0, 0, -5832]), p_from_ints([1, -11]))

    # 1. Shared characteristic polynomial of Stahl's M_8 and PKG's M + row identities
    M8 = [
        [p_from_ints([0]), p_from_ints([0, 162]), p_from_ints([54])],
        [p_from_ints([0, 0, 24]), p_from_ints([0, 72]), p_from_ints([12, 108])],
        [p_from_ints([0, 0, 11]), p_from_ints([0, 15, 117]), p_from_ints([1, 72])],
    ]
    MPKG = [
        [p_from_ints([1, 72]), p_from_ints([6, 54]), p_from_ints([27])],
        [p_from_ints([0, 30, 234]), p_from_ints([0, 72]), p_from_ints([0, 162])],
        [p_from_ints([0, 0, 22]), p_from_ints([0, 0, 24]), p_from_ints([0])],
    ]
    assert charpoly_3x3(M8) == (A1, A2, A3)
    assert charpoly_3x3(MPKG) == (A1, A2, A3)

    w_row = [p_from_ints([1, 1]), p_from_ints([1]), p_from_ints([1])]
    p_row = [p_from_ints([1, 7]), p_from_ints([2, 2]), p_from_ints([4])]
    q_row = [p_from_ints([0, 0, 2]), p_from_ints([0, 1]), p_from_ints([1])]

    # Check w*M - (33x-4)w - (39x+5)p = 11*q_row
    wM = row_mul_mat(w_row, MPKG)
    pM = row_mul_mat(p_row, MPKG)
    qM = row_mul_mat(q_row, MPKG)
    for j in range(3):
        lhs_w = p_sub(p_sub(wM[j], p_mul(p_from_ints([-4, 33]), w_row[j])), p_mul(p_from_ints([5, 39]), p_row[j]))
        assert lhs_w == p_scale(Fraction(11), q_row[j])
        lhs_p = p_sub(p_sub(pM[j], p_mul(p_from_ints([-4, -3, 324]), w_row[j])), p_mul(p_from_ints([5, 111]), p_row[j]))
        assert lhs_p == p_mul(p_from_ints([11, 72]), q_row[j])
        assert qM[j] == p_mul(p_from_ints([0, 0, 54]), p_row[j])
    checks["shared_charpoly_and_matrix_identities"] = True

    # 2. Generate W_n, P_n up to N = 25 and check M_8^(n-1) v_8 + coupled & elimination identities
    N_MAX = 25
    W: List[Poly] = [
        [Fraction(1, 27)],
        p_from_ints([1, 7]),
        p_from_ints([1, 139, 1120, 468]),
    ]
    P: List[Poly] = [
        [Fraction(4, 27)],
        p_from_ints([1, 19, 12]),
        p_from_ints([1, 175, 2560, 4176]),
    ]
    for n in range(3, N_MAX + 2):
        W.append(p_add(p_add(p_mul(A1, W[n - 1]), p_mul(A2, W[n - 2])), p_mul(A3, W[n - 3])))
        P.append(p_add(p_add(p_mul(A1, P[n - 1]), p_mul(A2, P[n - 2])), p_mul(A3, P[n - 3])))

    assert W[3] == p_from_ints([1, 391, 20326, 167094, 185436])

    # Verify M_8^(n-1) v_8 = (54 P_{n-1}, (P_n - W_n)/(3x), W_n)^T for n = 1..15
    v = [p_from_ints([8]), p_from_ints([4, 4]), p_from_ints([1, 7])]
    H_list: List[Poly] = [[Fraction(0)]]  # 1-indexed
    for n in range(1, 16):
        Hn = p_exact_div(p_sub(P[n], W[n]), p_from_ints([0, 3]))
        H_list.append(Hn)
        assert v[0] == p_scale(Fraction(54), P[n - 1])
        assert v[1] == Hn
        assert v[2] == W[n]
        if n >= 2:
            assert Hn[0] == Fraction(12)
            # Check 11 H_n = 24 W_n + 36(11x-1) W_{n-1} + 72(2-13x) P_{n-1}
            rhs_H = p_add(
                p_add(p_scale(Fraction(24), W[n]), p_mul(p_from_ints([-36, 396]), W[n - 1])),
                p_mul(p_from_ints([144, -936]), P[n - 1]),
            )
            assert p_scale(Fraction(11), Hn) == rhs_H
        v = mat_mul_vec(M8, v)

    # Verify (eq:wheel-pair), (eq:prism-elim), (eq:cross-elim), (eq:staggered), (eq:wheel-elim)
    for n in range(1, 16):
        assert W[n + 1] == p_add(
            p_add(p_mul(p_from_ints([-4, 33]), W[n]), p_mul(p_from_ints([5, 39]), P[n])),
            p_mul(p_from_ints([0, 0, 594]), P[n - 1]),
        )
        assert P[n + 1] == p_add(
            p_add(p_mul(p_from_ints([-4, -3, 324]), W[n]), p_mul(p_from_ints([5, 111]), P[n])),
            p_mul(p_from_ints([0, 0, 594, 3888]), P[n - 1]),
        )
        assert p_mul(p_from_ints([-4, -3, 324]), W[n + 1]) == p_add(
            p_add(p_mul(p_from_ints([-4, 33]), P[n + 1]), p_mul(p_from_ints([0, 108, -2160, 12636]), P[n])),
            p_mul(p_from_ints([0, 0, 0, -5832, 64152]), P[n - 1]),
        )
        if n >= 2:
            assert p_scale(Fraction(11), P[n]) == p_add(
                p_add(p_mul(p_from_ints([11, 72]), W[n]), p_mul(p_from_ints([0, -108, 1188]), W[n - 1])),
                p_mul(p_from_ints([0, 432, -2808]), P[n - 1]),
            )
            assert p_mul(p_from_ints([-40, -173, 2028]), P[n]) == p_add(
                p_sub(p_mul(p_from_ints([-8, 52]), W[n + 1]), p_mul(p_from_ints([32, -351, 2508]), W[n])),
                p_mul(p_from_ints([0, 0, 1188, -13068]), W[n - 1]),
            )
    checks["coupled_and_elimination_identities"] = True

    # 3. Exact rational lemmas, brackets & Prism (-1/10) Remark
    assert 51 * 51 - 4 * 17 * 972 == -63495 < 0
    assert W[2] == p_add(p_mul(p_from_ints([1, 132]), W[1]), p_from_ints([0, 0, 196, 468]))
    assert P[2] == p_sub(p_mul(p_from_ints([1, 156]), P[1]), p_from_ints([0, 0, 416, -2304]))

    assert p_eval(W[2], Fraction(-1, 7)) == Fraction(904, 343)
    assert p_eval(W[1], Fraction(-1, 10)) == Fraction(3, 10)
    assert p_eval(W[2], Fraction(-1, 10)) == Fraction(-271, 125)
    assert p_eval(W[3], Fraction(-1, 10)) == Fraction(10381, 625)
    assert Fraction(67, 5) - Fraction(5373, 125 * 7) - Fraction(15309, 1250 * 49) == Fraction(7) + Fraction(83, 8750)

    # Exact rational brackets for c (root of 324x^2-3x-4) and d (root of 2028x^2-173x-40):
    qc = p_from_ints([-4, -3, 324])
    qd = p_from_ints([-40, -173, 2028])
    assert p_eval(qc, Fraction(-11, 100)) == Fraction(313, 1250) > 0
    assert p_eval(qc, Fraction(-1, 10)) == Fraction(-23, 50) < 0
    assert p_eval(qd, Fraction(-11, 100)) == Fraction(4461, 1250) > 0
    assert p_eval(qd, Fraction(-1, 10)) == Fraction(-121, 50) < 0
    # Strict ordering c < -105/1000 < d < -1/10:
    assert p_eval(qc, Fraction(-105, 1000)) < 0 < p_eval(qd, Fraction(-105, 1000))
    # Tighter bracket for d: -104123/1000000 < d < -104122/1000000
    d_lo = Fraction(-104123, 1000000)
    d_hi = Fraction(-104122, 1000000)
    assert p_eval(qd, d_lo) > 0 > p_eval(qd, d_hi)

    # Exact Prism (-1/10) Remark: t_n = 27 * 50^n * P_n(-1/10)
    t_seq = [4, -1053, 332370]
    for n in range(3, 16):
        t_seq.append(-670 * t_seq[n - 1] - 107460 * t_seq[n - 2] + 1530900 * t_seq[n - 3])
    for n in range(16):
        assert Fraction(t_seq[n], 27 * (50 ** n)) == p_eval(P[n], Fraction(-1, 10))
    # Alternates strictly through n = 14, FIRST fails at n = 15 (t_14 > 0 and t_15 > 0)
    for n in range(14):
        assert t_seq[n] * t_seq[n + 1] < 0
    assert t_seq[14] > 0 and t_seq[15] > 0
    p14_val = p_eval(P[14], Fraction(-1, 10))
    p15_val = p_eval(P[15], Fraction(-1, 10))
    assert int(p14_val) == 1408265642
    assert int(p15_val) == 16778236279
    assert Fraction(11) < p15_val / p14_val < Fraction(12)
    checks["exact_brackets_and_prism_remark_n15"] = True

    # 4. Exact zero-float Sturm-sequence root & strict-interlacing certification for n = 1..10
    interlace_max = 10
    lin_10 = p_from_ints([1, 10])
    one_minus_x = p_from_ints([1, -1])
    for n in range(1, interlace_max + 1):
        assert p_deg(W[n]) == (3 * n) // 2
        assert p_deg(P[n]) == (3 * n + 1) // 2
        assert exact_interlaces(W[n], P[n])
        assert exact_interlaces(P[n], W[n + 1])
        assert exact_interlaces(p_mul(lin_10, W[n]), W[n + 1])
        # Zero-free interval [d, -1/10] (checked on [d_lo, -1/10] which strictly contains [d, -1/10]!)
        assert sturm_count_open_interval(W[n], Fraction(-1, 10), Fraction(0)) == n - 1
        assert sturm_count_open_interval(W[n], d_lo, Fraction(-1, 10)) == 0
        # Corollary 2: 54 P_{n-1} < H_n < W_n (n >= 2)
        if n >= 2:
            Hn = H_list[n]
            assert p_deg(Hn) == (3 * n - 1) // 2
            assert exact_interlaces(p_scale(Fraction(54), P[n - 1]), Hn)
            assert exact_interlaces(Hn, W[n])
        # Corollary 3: extensions f_n = (P_n - 4x W_n)/(1-x) and g_n = (4 W_n - P_n)/(1-x)
        fn = p_exact_div(p_sub(P[n], p_mul(p_from_ints([0, 4]), W[n])), one_minus_x)
        gn = p_exact_div(p_sub(p_scale(Fraction(4), W[n]), P[n]), one_minus_x)
        assert p_deg(fn) == (3 * n) // 2
        assert p_deg(gn) == (3 * n - 1) // 2
        assert p_add(fn, gn) == p_scale(Fraction(4), W[n])
        assert p_add(fn, p_mul(p_from_ints([0, 1]), gn)) == P[n]
        assert exact_interlaces(W[n], fn)
        assert exact_interlaces(fn, P[n])
        assert exact_interlaces(gn, fn)
    checks["exact_sturm_strict_interlacing_n1_to_10"] = True

    # 5. Coefficientwise dominance [x^g]W_n <= [x^g]P_n <= [x^g]W_{n+1} and Newton log-concavity for n = 1..25
    for n in range(1, N_MAX + 1):
        # All coefficients positive integers
        assert all(c.denominator == 1 and c > 0 for c in W[n])
        assert all(c.denominator == 1 and c > 0 for c in P[n])
        # Coefficientwise dominance
        for g in range(len(W[n + 1])):
            cw = W[n][g] if g < len(W[n]) else Fraction(0)
            cp = P[n][g] if g < len(P[n]) else Fraction(0)
            cwn = W[n + 1][g]
            assert cw <= cp <= cwn
        # Newton log-concavity (and ultra-log-concavity check? standard log-concavity c_g^2 >= c_{g-1}*c_{g+1})
        for poly in (W[n], P[n]):
            for g in range(1, len(poly) - 1):
                assert poly[g] * poly[g] >= poly[g - 1] * poly[g + 1]
    checks["coeff_dominance_and_log_concavity_n1_to_25"] = True

    assert all(checks.values())
    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    payload = {
        "paper": "arXiv:2612.06072",
        "title": "Interlacing of genus polynomials for iterated 3-wheels and 3-prisms",
        "checks": checks,
        "algebraic_summary": {
            "shared_charpoly_M8_and_MPKG": True,
            "diag_dominance_discriminant": -63495,
            "ratio_7_margin_at_neg_one_tenth": "83/8750",
            "root_ordering": "-11/100 < c < -105/1000 < d < -1/10",
            "d_bracket": ["-104123/1000000", "-104122/1000000"],
        },
        "prism_remark_n15": {
            "first_sign_failure_index": 15,
            "floor_P14_neg_one_tenth": 1408265642,
            "floor_P15_neg_one_tenth": 16778236279,
            "ratio_in_11_12": True,
        },
        "sturm_interlacing_max_n": interlace_max,
        "dominance_and_log_concavity_max_n": N_MAX,
        "deg_W25": p_deg(W[25]),
        "deg_P25": p_deg(P[25]),
    }
    canon = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    sha256 = hashlib.sha256(canon).hexdigest()
    cert = {"payload": payload, "sha256": sha256, "elapsed_ms": elapsed_ms}

    out_path = Path(__file__).resolve().parent.parent / "certificates" / "iterated_3wheel_3prism_genus_cert.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(cert, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"OVERALL: ALL PASS ({len(checks)}/{len(checks)} check groups, {elapsed_ms} ms)")
    print(f"SHA256: {sha256}")


if __name__ == "__main__":
    main()
