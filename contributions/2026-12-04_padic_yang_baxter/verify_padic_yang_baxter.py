#!/usr/bin/env python3
"""Zero-float exact verification for arXiv:2611.41451 (Yang-Baxter Operator over Q_p)."""

from __future__ import annotations

import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Multivariate Laurent Polynomials & Rational Functions Q(X_1, ...)
# ---------------------------------------------------------------------------
class LPoly:
    """Sparse multivariate Laurent polynomial with Fraction coefficients."""

    __slots__ = ("nvars", "terms")

    def __init__(self, nvars: int, terms: Dict[Tuple[int, ...], Fraction] | None = None):
        self.nvars = nvars
        clean: Dict[Tuple[int, ...], Fraction] = {}
        if terms:
            for exp, coeff in terms.items():
                c = Fraction(coeff)
                if c != 0:
                    clean[exp] = c
        self.terms = clean

    @classmethod
    def const(cls, nvars: int, val: int | Fraction) -> "LPoly":
        c = Fraction(val)
        if c == 0:
            return cls(nvars, {})
        return cls(nvars, {(0,) * nvars: c})

    @classmethod
    def var(cls, nvars: int, idx: int, power: int = 1) -> "LPoly":
        exp = [0] * nvars
        exp[idx] = power
        return cls(nvars, {tuple(exp): Fraction(1)})

    def is_zero(self) -> bool:
        return len(self.terms) == 0

    def __add__(self, other: "LPoly") -> "LPoly":
        res = dict(self.terms)
        for exp, c in other.terms.items():
            nc = res.get(exp, Fraction(0)) + c
            if nc == 0:
                res.pop(exp, None)
            else:
                res[exp] = nc
        return LPoly(self.nvars, res)

    def __neg__(self) -> "LPoly":
        return LPoly(self.nvars, {e: -c for e, c in self.terms.items()})

    def __sub__(self, other: "LPoly") -> "LPoly":
        return self + (-other)

    def __mul__(self, other: "LPoly") -> "LPoly":
        res: Dict[Tuple[int, ...], Fraction] = {}
        n = self.nvars
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                exp = tuple(e1[i] + e2[i] for i in range(n))
                nc = res.get(exp, Fraction(0)) + c1 * c2
                if nc == 0:
                    res.pop(exp, None)
                else:
                    res[exp] = nc
        return LPoly(n, res)

    def scale(self, k: int | Fraction) -> "LPoly":
        f = Fraction(k)
        if f == 0:
            return LPoly.const(self.nvars, 0)
        return LPoly(self.nvars, {e: c * f for e, c in self.terms.items()})

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LPoly):
            return False
        return self.nvars == other.nvars and self.terms == other.terms


class RatFunc:
    """Exact element num/den in Q(X_1, ..., X_k) with cross-multiplied equality."""

    __slots__ = ("num", "den")

    def __init__(self, num: LPoly, den: LPoly | None = None):
        if den is None:
            den = LPoly.const(num.nvars, 1)
        if den.is_zero():
            raise ZeroDivisionError("Zero denominator in RatFunc")
        self.num = num
        self.den = den

    @classmethod
    def from_const(cls, nvars: int, val: int | Fraction) -> "RatFunc":
        return cls(LPoly.const(nvars, val))

    @classmethod
    def from_lpoly(cls, p: LPoly) -> "RatFunc":
        return cls(p)

    def __add__(self, other: "RatFunc") -> "RatFunc":
        if self.den == other.den:
            return RatFunc(self.num + other.num, self.den)
        return RatFunc(self.num * other.den + other.num * self.den, self.den * other.den)

    def __neg__(self) -> "RatFunc":
        return RatFunc(-self.num, self.den)

    def __sub__(self, other: "RatFunc") -> "RatFunc":
        return self + (-other)

    def __mul__(self, other: "RatFunc") -> "RatFunc":
        return RatFunc(self.num * other.num, self.den * other.den)

    def __truediv__(self, other: "RatFunc") -> "RatFunc":
        return RatFunc(self.num * other.den, self.den * other.num)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RatFunc):
            return False
        return (self.num * other.den - other.num * self.den).is_zero()


def gamma_p_rf(p: int, X: LPoly) -> RatFunc:
    """Gamma_p(a) = (1 - p^{a-1}) / (1 - p^{-a}) where X = p^a."""
    n = X.nvars
    one = LPoly.const(n, 1)
    # Multiply num & den by p * X to keep Laurent polynomial clean:
    # (1 - X/p) / (1 - 1/X) = X*(p - X) / (p*(X - 1))
    num = X * (LPoly.const(n, p) - X)
    den = (X - one).scale(p)
    return RatFunc(num, den)


def r_rf(p: int, X: LPoly) -> RatFunc:
    """r(a) = (p - 1) / (p^{1-a} - 1) where X = p^a -> ((p-1)*X)/(p - X)."""
    n = X.nvars
    num = X.scale(p - 1)
    den = LPoly.const(n, p) - X
    return RatFunc(num, den)


def inv_var(nvars: int, num_factor: int | Fraction, monomial: LPoly) -> LPoly:
    """Helper for monomial replacement."""
    return monomial.scale(num_factor)


def verify_local_gamma_and_unbalanced() -> Dict[str, object]:
    primes = [2, 3, 5, 7, 11]
    checked = []
    for p in primes:
        # Univariate Q(X): Gamma_p(a)*Gamma_p(1-a) = 1 and r(a)+r(2-a) = 1-p
        X = LPoly.var(1, 0, 1)
        Xinv = LPoly.var(1, 0, -1)
        one = LPoly.const(1, 1)

        Xp_1ma = Xinv.scale(p)        # p^{1-a} = p * X^{-1}
        Xp_2ma = Xinv.scale(p * p)    # p^{2-a} = p^2 * X^{-1}

        g_a = gamma_p_rf(p, X)
        g_1ma = gamma_p_rf(p, Xp_1ma)
        assert g_a * g_1ma == RatFunc.from_const(1, 1), f"Reflection failed for p={p}"

        r_a = r_rf(p, X)
        r_2ma = r_rf(p, Xp_2ma)
        assert r_a + r_2ma == RatFunc.from_const(1, 1 - p), f"r involution failed for p={p}"

        # Bivariate Q(X1, X2) with X3 = p / (X1 * X2) so a1 + a2 + a3 = 1
        X1 = LPoly.var(2, 0, 1)
        X2 = LPoly.var(2, 1, 1)
        X1i = LPoly.var(2, 0, -1)
        X2i = LPoly.var(2, 1, -1)
        X3 = (X1i * X2i).scale(p)  # p * X1^{-1} * X2^{-1}

        # Lemma lem:unbalanced coefficients under a1+a2+a3=1:
        # 1-a1 -> p*X1i, 1-a2 -> p*X2i, 1-a3 -> p*X3^{-1} = X1*X2
        # 2-a1-a2 -> p^2*X1i*X2i, 3-a1-a2-a3 = 2 -> p^2
        one_rf = RatFunc.from_const(2, 1)
        p_inv = Fraction(1, p)
        c1_from_def = (
            r_rf(p, X1i.scale(p))
            + r_rf(p, X2i.scale(p))
            - r_rf(p, (X1i * X2i).scale(p * p))
            - one_rf
        ) * RatFunc.from_const(2, p_inv)
        c2_from_def = (
            r_rf(p, (X1i * X2i).scale(p * p))
            + r_rf(p, X1 * X2)
            - r_rf(p, LPoly.const(2, p * p))  # r(2) = -p
            - one_rf
        ) * RatFunc.from_const(2, p_inv)
        assert c2_from_def == RatFunc.from_const(2, 0), f"Balanced C2 != 0 for p={p}"

        gam_prod = gamma_p_rf(p, X1) * gamma_p_rf(p, X2) * gamma_p_rf(p, X3)
        assert c1_from_def == gam_prod, f"STR C1 != Gamma product for p={p}"
        checked.append(p)

    return {"primes_checked": checked, "gamma_reflection": True, "r_involution": True, "unbalanced_collapse": True}


# ---------------------------------------------------------------------------
# 2. Exact Ultrametric 4-Point Shell Integral & Bailey Involution
# ---------------------------------------------------------------------------
def lpoly_monomial_inv(X: LPoly) -> LPoly:
    """Invert a single-term Laurent monomial c * prod x_i^{e_i} -> (1/c) * prod x_i^{-e_i}."""
    assert len(X.terms) == 1
    return LPoly(X.nvars, {tuple(-e for e in exp): Fraction(1) / c for exp, c in X.terms.items()})


def rf_ball_lt(p: int, X: LPoly, radius_pow: int) -> RatFunc:
    """int_{|u|_p < p^r} |u|_p^{a-1} du = (r(1-a)/p) * (p^r)^a."""
    n = X.nvars
    mon_inv = lpoly_monomial_inv(X)
    r_1ma = r_rf(p, mon_inv.scale(p))
    exp0, c0 = next(iter(X.terms.items()))
    xr = LPoly(n, {tuple(e * radius_pow for e in exp0): c0 ** radius_pow})
    return r_1ma * RatFunc.from_lpoly(xr) * RatFunc.from_const(n, Fraction(1, p))


def rf_ball_gt(p: int, X: LPoly, radius_pow: int) -> RatFunc:
    """int_{|u|_p > p^r} |u|_p^{a-1} du = -(p - 1 + r(1-a))/p * (p^r)^a."""
    n = X.nvars
    mon_inv = lpoly_monomial_inv(X)
    r_1ma = r_rf(p, mon_inv.scale(p))
    exp0, c0 = next(iter(X.terms.items()))
    xr = LPoly(n, {tuple(e * radius_pow for e in exp0): c0 ** radius_pow})
    factor = (RatFunc.from_const(n, p - 1) + r_1ma) * RatFunc.from_const(n, Fraction(-1, p))
    return factor * RatFunc.from_lpoly(xr)


def fourpoint_cluster_integral(p: int, N: int, X1: LPoly, X2: LPoly, X3: LPoly, X4: LPoly) -> RatFunc:
    """
    Exact ultrametric shell evaluation of I(a1,a2,a3,a4) = int_{Q_p} prod |x_j - x0|_p^{a_j-1} dx0
    under a1+a2+a3+a4=2 for |x1-x2|_p = 1, |x3-x4|_p = 1, |x1-x3|_p = p^N (N >= 1), p >= 3.
    Configuration: x1=0, x2=1, x3=p^{-N}, x4=p^{-N}+1.
    """
    n = X1.nvars
    pN = Fraction(p) ** N
    # Weight helpers for constant factors (|x_j-x0|_p = p^N => (p^N)^{a_j - 1} = X_j^N / p^N)
    def pow_pN(Xj: LPoly) -> RatFunc:
        # Evaluate (p^N)^{a_j - 1}
        exp0 = next(iter(Xj.terms.keys()))
        c0 = next(iter(Xj.terms.values()))
        # X_j^N = (c0^N) * var^{N*exp0}
        xN = LPoly(n, {tuple(e * N for e in exp0): c0 ** N})
        return RatFunc.from_lpoly(xN.scale(Fraction(1, p ** N)))

    w1_N = pow_pN(X1)
    w2_N = pow_pN(X2)
    w3_N = pow_pN(X3)
    w4_N = pow_pN(X4)

    # Disjoint partition of Q_p for x1=0, x2=1, x3=p^{-N}, x4=p^{-N}+1 (p >= 3):
    # Region A: |x0|_p <= 1 (x0 near cluster {0,1}): |x0-x3| = |x0-x4| = p^N
    #   A1: |x0 - 0|_p < 1 (|x0-1|=1): int |x0|^{a1-1} = rf_ball_lt(X1, 0)
    #   A2: |x0 - 1|_p < 1 (|x0-0|=1): int |u|^{a2-1} = rf_ball_lt(X2, 0)
    #   A3: |x0|_p = 1 and |x0-1|_p = 1 (measure (p-2)/p): weight 1 * 1
    part_A = (rf_ball_lt(p, X1, 0) + rf_ball_lt(p, X2, 0) + RatFunc.from_const(n, Fraction(p - 2, p))) * w3_N * w4_N

    # Region B: 1 < |x0|_p < p^N: |x0-0| = |x0-1| = |x0|, |x0-x3| = |x0-x4| = p^N
    #   int_{1 < |u| < p^N} |u|^{a1+a2-2} du = rf_shell(a1+a2-1, 0, N)
    #   Notice a1+a2-1 has X_{a1+a2-1} = X1 * X2 / p
    #   And shell_{1 < |u| < p^N} |u|^{A-1} = ball_lt(A, N) - ball_lt(A, 0) - ((p-1)/p * 1^{A})
    def shell_lt(A: LPoly, m: int, r: int) -> RatFunc:
        # int_{p^m < |u| < p^r} |u|^{a-1} du = (r(1-a)/p) * (p^r)^a - (p-1+r(1-a))/p * (p^m)^a  [eq:shell-int]
        return rf_ball_lt(p, A, r) + rf_ball_gt(p, A, m)  # wait eq:shell-int has - (p-1+r(1-a))/p * ell^a = + ball_gt(m)!

    # Wait: check eq:shell-int for a = 1 (measure of p^m < |u| < p^r):
    # At a=1, r(0) = (p-1)/(1-1) Wait! Better verify sum of spheres explicitly for N=1,2,3!
    # For finite k in {1, ..., N-1}, sphere |u|_p = p^k has measure (1-1/p)*p^k, integrand p^{k(a1+a2-2)}:
    X12 = X1 * X2
    part_B = RatFunc.from_const(n, 0)
    for k in range(1, N):
        # (1 - 1/p) * p^k * (p^k)^{a1+a2-2} = (1 - 1/p) * p^{-k} * (X1*X2)^k
        # Note X_j = coeff * mon, expand X12^k cleanly
        X12k = LPoly.const(n, 1)
        for _ in range(k):
            X12k = X12k * X12
        term = RatFunc.from_lpoly(X12k.scale(Fraction(p - 1, p) * Fraction(1, p ** k)))
        part_B = part_B + term * w3_N * w4_N

    # Region C: B(x3, < p^N) i.e. |x0 - p^{-N}|_p < p^N (where |x0-0| = |x0-1| = p^N):
    #   C1: |x0-x3| < 1
    #   C2: |x0-x4| < 1
    #   C3: |x0-x3|=|x0-x4|=1 (measure (p-2)/p)
    #   C4: 1 < |u|_p < p^N (spheres k=1..N-1 around x3)
    part_C_near = rf_ball_lt(p, X3, 0) + rf_ball_lt(p, X4, 0) + RatFunc.from_const(n, Fraction(p - 2, p))
    X34 = X3 * X4
    for k in range(1, N):
        X34k = LPoly.const(n, 1)
        for _ in range(k):
            X34k = X34k * X34
        part_C_near = part_C_near + RatFunc.from_lpoly(X34k.scale(Fraction(p - 1, p) * Fraction(1, p ** k)))
    part_C = part_C_near * w1_N * w2_N

    # Region D: |x0|_p = p^N, NOT in B(0, < p^N) and NOT in B(p^{-N}, < p^N)
    #   Cosets in p^{-N} Z_p / p^{-N+1} Z_p: there are p cosets, 1 is B(0, < p^N), 1 is B(p^{-N}, < p^N),
    #   leaving p-2 cosets, each of measure p^{N-1}!
    #   On each, all 4 distances equal p^N!
    part_D = RatFunc.from_const(n, (p - 2) * (p ** (N - 1))) * w1_N * w2_N * w3_N * w4_N

    # Region E: |x0|_p > p^N: all 4 distances equal |x0|_p, integrand |x0|_p^{a1+a2+a3+a4-4} = |x0|_p^{-2}!
    #   int_{|x0|_p > p^N} |x0|_p^{-2} dx0 = sum_{k >= N+1} (1 - 1/p) p^k * p^{-2k}
    #   = (1 - 1/p) * p^{-(N+1)} / (1 - 1/p) = p^{-(N+1)} !! (Constant, independent of a_j!)
    part_E = RatFunc.from_const(n, Fraction(1, p ** (N + 1)))

    return part_A + part_B + part_C + part_D + part_E


def verify_fourpoint_and_bailey() -> Dict[str, object]:
    # Work in Q(X1, X2, X3) with X4 = p^2 / (X1*X2*X3) so a1+a2+a3+a4 = 2
    X1 = LPoly.var(3, 0, 1)
    X2 = LPoly.var(3, 1, 1)
    X3 = LPoly.var(3, 2, 1)
    X1i = LPoly.var(3, 0, -1)
    X2i = LPoly.var(3, 1, -1)
    X3i = LPoly.var(3, 2, -1)

    tested = []
    for p in [3, 5, 7]:
        X4 = (X1i * X2i * X3i).scale(p * p)
        # Dual exponents b = (1-a2, 1-a1, 1-a4, 1-a3):
        Y1 = X2i.scale(p)
        Y2 = X1i.scale(p)
        Y3 = (X1 * X2 * X3).scale(Fraction(1, p))  # p^{1-a4} = p^{-1}*X1*X2*X3
        Y4 = X3i.scale(p)

        gam4 = gamma_p_rf(p, X1) * gamma_p_rf(p, X2) * gamma_p_rf(p, X3) * gamma_p_rf(p, X4)
        for N in [1, 2, 3]:
            I_lhs = fourpoint_cluster_integral(p, N, X1, X2, X3, X4)
            I_rhs = fourpoint_cluster_integral(p, N, Y1, Y2, Y3, Y4)
            # |x12/x34|_p = 1/1 = 1 so prefactor is 1^{...} = 1!
            assert I_lhs == gam4 * I_rhs, f"Four-point involution failed at p={p}, N={N}"
            tested.append((p, N))

    # Also test discrete unequal |x12/x34|_p via change: take N=1 vs scaled distance check + Bailey involution
    # Symbolic Bailey chain degree conservation: sum_j a_j = 2 -> b_j = 1 - a_{sigma(j)} => sum b_j = 2 and b(b(a)) == a
    a = (Fraction(1, 5), Fraction(2, 7), Fraction(3, 11), 2 - Fraction(1, 5) - Fraction(2, 7) - Fraction(3, 11))
    b = (1 - a[1], 1 - a[0], 1 - a[3], 1 - a[2])
    c = (1 - b[1], 1 - b[0], 1 - b[3], 1 - b[2])
    assert sum(b) == 2 and c == a

    return {"fourpoint_configs_verified": tested, "bailey_involution": True}


# ---------------------------------------------------------------------------
# 3. Coxeter Group S_6 & Intertwiner Labels (Section 3)
# ---------------------------------------------------------------------------
def compose_perm(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    """Composition (p o q)(i) = p[q[i]]."""
    return tuple(p[q[i]] for i in range(len(p)))


def adj_transposition(n: int, i: int) -> Tuple[int, ...]:
    """s_i (1-indexed: swaps index i-1 and i)."""
    lst = list(range(n))
    lst[i - 1], lst[i] = lst[i], lst[i - 1]
    return tuple(lst)


def verify_coxeter_and_intertwiners() -> Dict[str, object]:
    s = {i: adj_transposition(6, i) for i in range(1, 6)}
    id6 = tuple(range(6))
    for i in range(1, 6):
        assert compose_perm(s[i], s[i]) == id6
    for i in range(1, 5):
        lhs = compose_perm(s[i], compose_perm(s[i + 1], s[i]))
        rhs = compose_perm(s[i + 1], compose_perm(s[i], s[i + 1]))
        assert lhs == rhs
    for i in range(1, 6):
        for j in range(i + 2, 6):
            assert compose_perm(s[i], s[j]) == compose_perm(s[j], s[i])

    def Rop(i: int) -> Tuple[int, ...]:
        # s_{i+1} s_i s_{i+2} s_{i+1} maps (u,v) block across two variables
        res = s[i + 1]
        res = compose_perm(res, s[i])
        res = compose_perm(res, s[i + 2])
        res = compose_perm(res, s[i + 1])
        return res

    R12 = Rop(1)  # swaps (0,1) with (2,3) in (lambda1,lambda2,lambda3,lambda4,...)
    R23 = Rop(3)  # swaps (2,3) with (4,5)
    assert R12[:4] == (2, 3, 0, 1)
    lhs_ybe = compose_perm(R12, compose_perm(R23, R12))
    rhs_ybe = compose_perm(R23, compose_perm(R12, R23))
    assert lhs_ybe == rhs_ybe == (4, 5, 2, 3, 0, 1)

    # Exact representation-label evolution through R(delta; g1, g2) = D12(A) M1(B) M2(C) D12(E)
    # over Q(delta, g1, g2)
    def track_labels(delta: Fraction, g1: Fraction, g2: Fraction) -> Tuple[Tuple[Fraction, Fraction], ...]:
        A = delta + g1 + g2
        B = delta + g1 - g2
        C = delta - g1 + g2
        E = delta - g1 - g2
        r0 = (Fraction(1, 2) + g1, Fraction(1, 2) + g2)
        r1 = (r0[0] + E / 2, r0[1] + E / 2)
        assert r1 == ((1 + B) / 2, (1 + C) / 2)
        r2 = (1 - r1[0], r1[1])  # M1(B): 1 - rho_1
        assert r2 == ((1 - B) / 2, (1 + C) / 2)
        r3 = (r2[0], 1 - r2[1])  # M2(C): 1 - rho_2
        assert r3 == ((1 - B) / 2, (1 - C) / 2)
        r4 = (r3[0] + A / 2, r3[1] + A / 2)
        assert r4 == (Fraction(1, 2) + g2, Fraction(1, 2) + g1)
        return (r0, r1, r2, r3, r4)

    for d_num in [0, 3, -5, 7]:
        d = Fraction(d_num, 11)
        g1, g2 = Fraction(2, 9), Fraction(-4, 13)
        fwd = track_labels(d, g1, g2)
        bwd = track_labels(-d, g2, g1)
        assert bwd[-1] == fwd[0]
        # Exponent inversion identity: (-E, -B, -C, -A) at (-delta, g2, g1)
        A1, B1, C1, E1 = d + g1 + g2, d + g1 - g2, d - g1 + g2, d - g1 - g2
        A2, B2, C2, E2 = -d + g2 + g1, -d + g2 - g1, -d - g2 + g1, -d - g2 - g1
        assert (A2, B2, C2, E2) == (-E1, -B1, -C1, -A1)

    return {"S6_R12": list(R12), "ybe_perm_verified": list(lhs_ybe), "intertwiner_labels_verified": True}


# ---------------------------------------------------------------------------
# 4. Exact Ring Q[x]/(x^8 - (p-1)x^4 + 1) & Brute-Force Potts / Jones Sum
# ---------------------------------------------------------------------------
class QQuartic:
    """Exact arithmetic in Q[x]/(x^8 - (p-1)x^4 + 1) where x = t_p^{1/4}."""

    __slots__ = ("p", "c")

    def __init__(self, p: int, coeffs: List[Fraction] | Tuple[Fraction, ...]):
        self.p = p
        raw = [Fraction(v) for v in coeffs] + [Fraction(0)] * max(0, 8 - len(coeffs))
        # Reduce degree >= 8 using x^8 = (p-1)x^4 - 1
        while len(raw) > 8:
            top = raw.pop()
            if top != 0:
                deg = len(raw)  # x^deg = x^{deg-8} * ((p-1)x^4 - 1)
                raw[deg - 4] += top * (p - 1)
                raw[deg - 8] -= top
        self.c = tuple(raw[:8])

    @classmethod
    def one(cls, p: int) -> "QQuartic":
        return cls(p, [Fraction(1)])

    @classmethod
    def zero(cls, p: int) -> "QQuartic":
        return cls(p, [])

    @classmethod
    def xpow(cls, p: int, k: int) -> "QQuartic":
        """Exact x^k including negative powers via x^{-1} = (p-1)x^3 - x^7."""
        if k == 0:
            return cls.one(p)
        if k > 0:
            v = [Fraction(0)] * (k + 1)
            v[k] = Fraction(1)
            return cls(p, v)
        # x^{-1} = (p-1)x^3 - x^7
        xinv = cls(p, [0, 0, 0, p - 1, 0, 0, 0, -1])
        res = cls.one(p)
        for _ in range(-k):
            res = res * xinv
        return res

    def __add__(self, other: "QQuartic") -> "QQuartic":
        return QQuartic(self.p, [self.c[i] + other.c[i] for i in range(8)])

    def __sub__(self, other: "QQuartic") -> "QQuartic":
        return QQuartic(self.p, [self.c[i] - other.c[i] for i in range(8)])

    def __neg__(self) -> "QQuartic":
        return QQuartic(self.p, [-v for v in self.c])

    def __mul__(self, other: "QQuartic") -> "QQuartic":
        prod = [Fraction(0)] * 15
        for i in range(8):
            if self.c[i] == 0:
                continue
            for j in range(8):
                if other.c[j] != 0:
                    prod[i + j] += self.c[i] * other.c[j]
        return QQuartic(self.p, prod)

    def scale(self, k: Fraction | int) -> "QQuartic":
        f = Fraction(k)
        return QQuartic(self.p, [v * f for v in self.c])

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, QQuartic):
            return False
        return self.p == other.p and self.c == other.c

    def eval_scaled_root(self, scale_exp: int = 12) -> Tuple[int, int]:
        """
        Exact interval [lo, hi] for sum c_k x^k * 10^scale_exp where
        x^4 = t_p = ((p-1) + sqrt((p-1)^2 - 4)) / 2 >= 1 (for p >= 3).
        """
        assert self.p >= 3
        B = self.p - 1
        disc = B * B - 4  # p=3 -> 0; p>=5 -> > 0
        # Let M = 10^24 to get nested 4th root bounds with exact isqrt
        S = 10 ** (scale_exp + 18)  # extra guard digits
        sqrt_disc_lo = math.isqrt(disc * S * S)
        sqrt_disc_hi = sqrt_disc_lo if sqrt_disc_lo * sqrt_disc_lo == disc * S * S else sqrt_disc_lo + 1
        t_lo_num = B * S + sqrt_disc_lo  # divided by 2*S
        t_hi_num = B * S + sqrt_disc_hi
        # t_p = t_num / (2*S), x = t_p^{1/4}: scale x by S
        # x_lo <= S * (t_lo_num / (2*S))^{1/4} => x_lo^4 <= S^3 * t_lo_num / 2
        t_num_lo_4 = (S ** 3) * t_lo_num // 2
        t_num_hi_4 = ((S ** 3) * t_hi_num + 1) // 2
        u_lo = math.isqrt(t_num_lo_4)
        u_hi = math.isqrt(t_num_hi_4) + 1
        x_lo = math.isqrt(u_lo)
        x_hi = math.isqrt(u_hi) + 1
        # Accumulate c_k * x^k
        # Bound x^k / S^k in [xp_lo[k], xp_hi[k]] scaled by S
        xp_lo = [S]
        xp_hi = [S]
        for k in range(1, 8):
            xp_lo.append((xp_lo[-1] * x_lo) // S)
            xp_hi.append((xp_hi[-1] * x_hi + S - 1) // S)
        # sum_{k=0}^7 c_k * xp[k]
        num_lo = Fraction(0)
        num_hi = Fraction(0)
        for k in range(8):
            ck = self.c[k]
            if ck >= 0:
                num_lo += ck * xp_lo[k]
                num_hi += ck * xp_hi[k]
            else:
                num_lo += ck * xp_hi[k]
                num_hi += ck * xp_lo[k]
        div_factor = 10 ** 18
        lo_scaled = int(num_lo // div_factor)
        hi_scaled = int(-((-num_hi) // div_factor))
        return lo_scaled, hi_scaled


def potts_weights(p: int) -> Tuple[int, QQuartic, QQuartic, QQuartic, QQuartic, QQuartic, QQuartic]:
    """Return (q, D, alpha, Wp_eq, Wp_neq, Wm_eq, Wm_neq) in Q[x]/(P_p(x))."""
    q = p + 1
    x = QQuartic.xpow(p, 1)
    xinv = QQuartic.xpow(p, -1)
    x2 = QQuartic.xpow(p, 2)
    x2i = QQuartic.xpow(p, -2)
    x4 = QQuartic.xpow(p, 4)
    x4i = QQuartic.xpow(p, -4)
    one = QQuartic.one(p)
    D = -(x2 + x2i)
    alpha = -QQuartic.xpow(p, -3)
    # W_+ = x [1 - (1 + x^{-4}) delta], W_- = x^{-1} [1 - (1 + x^4) delta]
    Wp_neq = x
    Wp_eq = x * (one - (one + x4i))  # -x^{-3}
    Wm_neq = xinv
    Wm_eq = xinv * (one - (one + x4))  # -x^3
    return q, D, alpha, Wp_eq, Wp_neq, Wm_eq, Wm_neq


def checkerboard_jones_bruteforce(p: int, n_faces: int, edges: List[Tuple[int, int, int]], writhe: int) -> QQuartic:
    """
    Evaluate V_K(t_p) by exhaustive brute-force sum over all (p+1)^{n_faces} colorings!
    edges entries: (u, v, sign) with sign=+1 for W_+ and sign=-1 for W_-.
    """
    q, D, alpha, Wp_eq, Wp_neq, Wm_eq, Wm_neq = potts_weights(p)
    # Check D^2 = q and alpha * alpha^{-1} = 1
    assert D * D == QQuartic.one(p).scale(q)
    # D^{-1} = D / q since D^2 = q!
    D_inv = D.scale(Fraction(1, q))
    alpha_inv = -QQuartic.xpow(p, 3)
    assert alpha * alpha_inv == QQuartic.one(p)

    # Pre-multiply D^{-(n_faces + 1)} * alpha^{-writhe}
    pref = QQuartic.one(p)
    for _ in range(n_faces + 1):
        pref = pref * D_inv
    if writhe >= 0:
        for _ in range(writhe):
            pref = pref * alpha_inv
    else:
        for _ in range(-writhe):
            pref = pref * alpha

    total = QQuartic.zero(p)
    for spins in itertools.product(range(q), repeat=n_faces):
        term = QQuartic.one(p)
        for u, v, sgn in edges:
            eq = spins[u] == spins[v]
            if sgn > 0:
                term = term * (Wp_eq if eq else Wp_neq)
            else:
                term = term * (Wm_eq if eq else Wm_neq)
        total = total + term
    return pref * total


def verify_potts_and_jones() -> Dict[str, object]:
    primes = [2, 3, 5, 7, 11]
    knot_values: Dict[str, Dict[str, str]] = {}

    for p in primes:
        q, D, alpha, Wp_eq, Wp_neq, Wm_eq, Wm_neq = potts_weights(p)
        D_inv = D.scale(Fraction(1, q))
        alpha_inv = -QQuartic.xpow(p, 3)

        # Verify (W1): D^{-1} sum_rho W_+(s, rho) = alpha^{-1}, W_+(s,s) = alpha
        row_p = D_inv * (Wp_eq + Wp_neq.scale(q - 1))
        row_m = D_inv * (Wm_eq + Wm_neq.scale(q - 1))
        assert row_p == alpha_inv and row_m == alpha
        assert Wp_eq == alpha and Wm_eq == alpha_inv

        # Verify (W2) and (W3):
        assert Wp_eq * Wm_eq == QQuartic.one(p) and Wp_neq * Wm_neq == QQuartic.one(p)
        # Same spin s1 == s2 in W2: W_-*W_+ eq + (q-1)*neq^2 = q
        w2_same = Wm_eq * Wp_eq + (Wm_neq * Wp_neq).scale(q - 1)
        assert w2_same == QQuartic.one(p).scale(q)
        # Distinct spins s1 != s2 in W2:
        w2_diff = Wm_eq * Wp_neq + Wm_neq * Wp_eq + (Wm_neq * Wp_neq).scale(q - 2)
        assert w2_diff == QQuartic.zero(p)

        # Verify (W4) star-triangle over all 3-spin orbits (all eq, 2 eq, all distinct when q>=3)
        for s1, s2, s3 in [(0, 0, 0), (0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 1, 2)]:
            lhs_p = QQuartic.zero(p)
            lhs_m = QQuartic.zero(p)
            for rho in range(q):
                lhs_p = lhs_p + (Wp_eq if s1 == rho else Wp_neq) * (Wm_eq if s2 == rho else Wm_neq) * (Wp_eq if s3 == rho else Wp_neq)
                lhs_m = lhs_m + (Wm_eq if s1 == rho else Wm_neq) * (Wp_eq if s2 == rho else Wp_neq) * (Wm_eq if s3 == rho else Wm_neq)
            rhs_p = (Wm_eq if s1 == s2 else Wm_neq) * (Wm_eq if s2 == s3 else Wm_neq) * (Wp_eq if s3 == s1 else Wp_neq)
            rhs_m = (Wp_eq if s1 == s2 else Wp_neq) * (Wp_eq if s2 == s3 else Wp_neq) * (Wm_eq if s3 == s1 else Wm_neq)
            assert D_inv * lhs_p == rhs_p
            assert D_inv * lhs_m == rhs_m

        # Unknot (N=1, 0 edges, w=0) -> 1
        v_unknot = checkerboard_jones_bruteforce(p, 1, [], 0)
        assert v_unknot == QQuartic.one(p)

        # Trefoil 3_1: N=2 shaded faces, 3 parallel W_- edges, w=+3 -> t + t^3 - t^4
        tp = QQuartic.xpow(p, 4)
        tp2 = tp * tp
        tp3 = tp2 * tp
        tp4 = tp2 * tp2
        tp5 = tp4 * tp
        tp6 = tp3 * tp3
        tp7 = tp4 * tp3

        v_31 = checkerboard_jones_bruteforce(p, 2, [(0, 1, -1), (0, 1, -1), (0, 1, -1)], 3)
        expected_31 = tp + tp3 - tp4
        assert v_31 == expected_31, f"3_1 mismatch at p={p}"

        # Cinquefoil 5_1: N=2, 5 parallel W_- edges, w=5 -> t^2 + t^4 - t^5 + t^6 - t^7
        v_51 = checkerboard_jones_bruteforce(p, 2, [(0, 1, -1)] * 5, 5)
        expected_51 = tp2 + tp4 - tp5 + tp6 - tp7
        assert v_51 == expected_51, f"5_1 mismatch at p={p}"

        # Figure-eight 4_1 (alternating diagram -> all 4 Wu edges share W_+ sign, writhe w=0):
        # checkerboard graph on N=3 vertices has 2 parallel edges (0,1) and series edges (0,2), (2,1).
        v_41 = checkerboard_jones_bruteforce(p, 3, [(0, 1, 1), (0, 1, 1), (0, 2, 1), (2, 1, 1)], 0)
        expected_41_scalar = p * p - 3 * p + 1
        assert v_41 == QQuartic.one(p).scale(expected_41_scalar), f"4_1 mismatch at p={p}: {v_41.c}"

        entry: Dict[str, str] = {"V_4_1": str(expected_41_scalar)}
        if p >= 3:
            lo31, hi31 = v_31.eval_scaled_root(scale_exp=4)
            lo51, hi51 = v_51.eval_scaled_root(scale_exp=4)
            entry["V_3_1_scaled_1e4"] = f"[{lo31}, {hi31}]"
            entry["V_5_1_scaled_1e4"] = f"[{lo51}, {hi51}]"
        knot_values[str(p)] = entry

    # Verify Table 1 values (trefoil at p=3,5,7,11 scaled by 10^4: 10000, -1382820, -9501758, -86221019)
    expected_table1_31_1e4 = {
        "3": (10000, 10000),
        "5": (-1382821, -1382819),
        "7": (-9501759, -9501757),
        "11": (-86221020, -86221018),
    }
    for sp, (elo, ehi) in expected_table1_31_1e4.items():
        p = int(sp)
        tp = QQuartic.xpow(p, 4)
        tp3 = tp * tp * tp
        tp4 = tp3 * tp
        lo, hi = (tp + tp3 - tp4).eval_scaled_root(scale_exp=4)
        assert lo <= ehi and hi >= elo, f"Table 1 trefoil check failed at p={p}: [{lo},{hi}]"

    return {"primes": primes, "wu_W1_to_W4_verified": True, "knot_values": knot_values}


# ---------------------------------------------------------------------------
# 5. Temperley-Lieb Crossing Limit over Q[zeta]/(zeta^4 + 1)
# ---------------------------------------------------------------------------
class QCyc8:
    """Exact elements of Q[zeta]/(zeta^4 + 1), so zeta^2 + zeta^{-2} = 0."""

    __slots__ = ("c",)

    def __init__(self, coeffs: List[Fraction] | Tuple[Fraction, ...]):
        raw = [Fraction(v) for v in coeffs] + [Fraction(0)] * max(0, 4 - len(coeffs))
        while len(raw) > 4:
            top = raw.pop()
            if top != 0:
                raw[len(raw) - 4] -= top  # zeta^4 = -1
        self.c = tuple(raw[:4])

    @classmethod
    def zero(cls) -> "QCyc8":
        return cls([])

    @classmethod
    def one(cls) -> "QCyc8":
        return cls([1])

    def __add__(self, o: "QCyc8") -> "QCyc8":
        return QCyc8([self.c[i] + o.c[i] for i in range(4)])

    def __sub__(self, o: "QCyc8") -> "QCyc8":
        return QCyc8([self.c[i] - o.c[i] for i in range(4)])

    def __neg__(self) -> "QCyc8":
        return QCyc8([-v for v in self.c])

    def __mul__(self, o: "QCyc8") -> "QCyc8":
        prod = [Fraction(0)] * 7
        for i in range(4):
            for j in range(4):
                prod[i + j] += self.c[i] * o.c[j]
        return QCyc8(prod)

    def __eq__(self, o: object) -> bool:
        return isinstance(o, QCyc8) and self.c == o.c


def mat_mul(A: List[List[QCyc8]], B: List[List[QCyc8]]) -> List[List[QCyc8]]:
    n = len(A)
    res = [[QCyc8.zero() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            acc = QCyc8.zero()
            for k in range(n):
                acc = acc + A[i][k] * B[k][j]
            res[i][j] = acc
    return res


def verify_crossing_tl_and_chordal() -> Dict[str, object]:
    # Chordal integral I(s) = (p + r(-s)) / (p + 1) at s = -2 and s = 0
    chordal_zeros = []
    for p in [2, 3, 5, 7, 11]:
        X = LPoly.var(1, 0, 1)  # X = p^s
        X_neg = LPoly.var(1, 0, -1)  # p^{-s}
        I_from_r = (RatFunc.from_const(1, p) + r_rf(p, X_neg)) * RatFunc.from_const(1, Fraction(1, p + 1))
        # Direct formula eq:loop: p/(p+1) * (1 - p^{-2} X^{-1}) / (1 - p^{-1} X^{-1})
        I_loop = RatFunc(
            (X - LPoly.const(1, Fraction(1, p * p))).scale(p),
            (X - LPoly.const(1, Fraction(1, p))).scale(p + 1),
        )
        assert I_from_r == I_loop
        # Specialize s = -2 -> X = p^{-2} -> I(-2) = 0; s = 0 -> X = 1 -> I(0) = 1
        I_at_m2 = Fraction(p, p + 1) * (1 - Fraction(1, p * p) * p * p) / (1 - Fraction(1, p) * p * p)
        I_at_0 = Fraction(p, p + 1) * (1 - Fraction(1, p * p)) / (1 - Fraction(1, p))
        assert I_at_m2 == 0 and I_at_0 == 1
        chordal_zeros.append(p)

    # Reduced 2x2 Temperley-Lieb generators at loop = 0 (B_3 quotient: E1^2=0, E2^2=0, E1 E2 E1 = E1):
    z1 = QCyc8.one()
    z0 = QCyc8.zero()
    E1 = [[z0, z1], [z0, z0]]
    E2 = [[z0, z0], [z1, z0]]
    assert mat_mul(E1, E1) == [[z0, z0], [z0, z0]]
    assert mat_mul(E2, E2) == [[z0, z0], [z0, z0]]
    assert mat_mul(mat_mul(E1, E2), E1) == E1
    assert mat_mul(mat_mul(E2, E1), E2) == E2

    zeta = QCyc8([0, 1])
    zeta_inv = QCyc8([0, 0, 0, -1])  # -zeta^3 = zeta^{-1} since zeta^4 = -1
    assert zeta * zeta_inv == z1
    assert -(zeta * zeta) - (zeta_inv * zeta_inv) == z0

    def braid(E: List[List[QCyc8]], inv: bool = False) -> List[List[QCyc8]]:
        a, b = (zeta_inv, zeta) if inv else (zeta, zeta_inv)
        I2 = [[z1, z0], [z0, z1]]
        return [[a * I2[i][j] + b * E[i][j] for j in range(2)] for i in range(2)]

    B1, B1i = braid(E1, False), braid(E1, True)
    B2, B2i = braid(E2, False), braid(E2, True)
    I2 = [[z1, z0], [z0, z1]]
    assert mat_mul(B1, B1i) == I2 and mat_mul(B2, B2i) == I2
    assert mat_mul(mat_mul(B1, B2), B1) == mat_mul(mat_mul(B2, B1), B2)

    return {"chordal_loop_primes": chordal_zeros, "tl_loop0_braid_verified": True}


def main() -> int:
    gamma_res = verify_local_gamma_and_unbalanced()
    fourpt_res = verify_fourpoint_and_bailey()
    coxeter_res = verify_coxeter_and_intertwiners()
    potts_res = verify_potts_and_jones()
    tl_res = verify_crossing_tl_and_chordal()

    payload = {
        "arxiv_id": "2611.41451",
        "title": "Yang-Baxter Operator over the p-adic Numbers",
        "exact_arithmetic": "pure_stdlib_zero_float",
        "checks": {
            "gamma_and_unbalanced": gamma_res,
            "fourpoint_and_bailey": fourpt_res,
            "coxeter_and_intertwiners": coxeter_res,
            "potts_and_jones": potts_res,
            "crossing_tl_and_chordal": tl_res,
        },
        "overall": "ALL PASS",
    }
    raw_bytes = (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("cert_padic_yang_baxter.json")
    cert_path.write_bytes(raw_bytes)
    cert_sha = hashlib.sha256(raw_bytes).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
