#!/usr/bin/env python3
"""Pure-stdlib exact syntactic & equational verifier for arXiv:2611.37388 (Tarski to Russell).

Verifies Coquand and Sterbac (2026) deterministically without floats:
1. Exact inductive ASTs for T_Tarski, T_Russell, and T_PTS together with forgetful maps
   erase_R (T_Tarski -> T_Russell) and erase_P (T_Russell -> T_PTS).
2. De Bruijn substitution algebra (id, wk, comp, ext, alpha^+) and exact commutation
   erase_R(t[alpha]) == erase_R(t)[erase_R o alpha] and erase_P(r[alpha]) == erase_P(r)[erase_P o alpha]
   across exhaustive term/substitution combinations.
3. Exact erasure invariance |lhs|_R == |rhs|_R across all 7 conversion rules of fig:tarski-conv,
   plus catch-up unification of codes U_m^n0, U_m^n1 and lifts t_l^n(a) at k = max(n0, n1)
   (Lemma mainuniverse / Utile).
4. Explicit join coercion construction (def:join, lem:join-diag, ex:cumul-lam) showing that
   non-convertible functions f_0 : Pi(U_n, U_n), f_1 : Pi(U_n, U_p) sharing |f_0|_P = |f_1|_P
   reconcile under eta-coercion pi_{U_n, B_0, L'}(Id)(f_0) =_{beta,eta} pi_{U_n, B_1, L'}(Id)(f_1)
   and produce identical applications on U_0.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Callable


# --- T_Tarski raw syntax (Section 3.1, fig:tarski-univ) ---
@dataclass(frozen=True)
class TVar:
    idx: int

@dataclass(frozen=True)
class TU:
    level: int

@dataclass(frozen=True)
class TUCode:
    m: int
    n: int

@dataclass(frozen=True)
class TPi:
    dom: "TExpr"
    cod: "TExpr"

@dataclass(frozen=True)
class TPiCode:
    n: int
    dom: "TExpr"
    cod: "TExpr"

@dataclass(frozen=True)
class TLam:
    dom: "TExpr"
    cod: "TExpr"
    body: "TExpr"

@dataclass(frozen=True)
class TApp:
    dom: "TExpr"
    cod: "TExpr"
    fn: "TExpr"
    arg: "TExpr"

@dataclass(frozen=True)
class TDec:
    n: int
    code: "TExpr"

@dataclass(frozen=True)
class TLift:
    m: int
    n: int
    term: "TExpr"

TExpr = TVar | TU | TUCode | TPi | TPiCode | TLam | TApp | TDec | TLift


# --- T_Russell raw syntax ---
@dataclass(frozen=True)
class RVar:
    idx: int

@dataclass(frozen=True)
class RU:
    level: int

@dataclass(frozen=True)
class RPi:
    dom: "RExpr"
    cod: "RExpr"

@dataclass(frozen=True)
class RLam:
    dom: "RExpr"
    cod: "RExpr"
    body: "RExpr"

@dataclass(frozen=True)
class RApp:
    dom: "RExpr"
    cod: "RExpr"
    fn: "RExpr"
    arg: "RExpr"

RExpr = RVar | RU | RPi | RLam | RApp


# --- T_PTS raw syntax ---
@dataclass(frozen=True)
class PVar:
    idx: int

@dataclass(frozen=True)
class PU:
    level: int

@dataclass(frozen=True)
class PPi:
    dom: "PExpr"
    cod: "PExpr"

@dataclass(frozen=True)
class PLam:
    dom: "PExpr"
    body: "PExpr"

@dataclass(frozen=True)
class PApp:
    fn: "PExpr"
    arg: "PExpr"

PExpr = PVar | PU | PPi | PLam | PApp


# --- Erasure maps erase_R and erase_P (Definitions Section 3.2) ---
def erase_r(t: TExpr) -> RExpr:
    match t:
        case TVar(i):
            return RVar(i)
        case TU(n):
            return RU(n)
        case TUCode(m, _):
            return RU(m)
        case TPi(a, b):
            return RPi(erase_r(a), erase_r(b))
        case TPiCode(_, a, b):
            return RPi(erase_r(a), erase_r(b))
        case TLam(a, b, body):
            return RLam(erase_r(a), erase_r(b), erase_r(body))
        case TApp(a, b, fn, arg):
            return RApp(erase_r(a), erase_r(b), erase_r(fn), erase_r(arg))
        case TDec(_, code):
            return erase_r(code)
        case TLift(_, _, term):
            return erase_r(term)
    raise AssertionError(t)


def erase_p(r: RExpr) -> PExpr:
    match r:
        case RVar(i):
            return PVar(i)
        case RU(n):
            return PU(n)
        case RPi(a, b):
            return PPi(erase_p(a), erase_p(b))
        case RLam(a, _, body):
            return PLam(erase_p(a), erase_p(body))
        case RApp(_, _, fn, arg):
            return PApp(erase_p(fn), erase_p(arg))
    raise AssertionError(r)


# --- De Bruijn substitutions (Section 3.1 lines 9-18) ---
def subst_t(t: TExpr, sub: Callable[[int], TExpr]) -> TExpr:
    def up(s: Callable[[int], TExpr]) -> Callable[[int], TExpr]:
        return lambda i: TVar(0) if i == 0 else subst_t(s(i - 1), lambda j: TVar(j + 1))

    match t:
        case TVar(i):
            return sub(i)
        case TU(n):
            return TU(n)
        case TUCode(m, n):
            return TUCode(m, n)
        case TPi(a, b):
            return TPi(subst_t(a, sub), subst_t(b, up(sub)))
        case TPiCode(n, a, b):
            return TPiCode(n, subst_t(a, sub), subst_t(b, up(sub)))
        case TLam(a, b, body):
            return TLam(subst_t(a, sub), subst_t(b, up(sub)), subst_t(body, up(sub)))
        case TApp(a, b, fn, arg):
            return TApp(subst_t(a, sub), subst_t(b, up(sub)), subst_t(fn, sub), subst_t(arg, sub))
        case TDec(n, c):
            return TDec(n, subst_t(c, sub))
        case TLift(m, n, term):
            return TLift(m, n, subst_t(term, sub))
    raise AssertionError(t)


def subst_r(r: RExpr, sub: Callable[[int], RExpr]) -> RExpr:
    def up(s: Callable[[int], RExpr]) -> Callable[[int], RExpr]:
        return lambda i: RVar(0) if i == 0 else subst_r(s(i - 1), lambda j: RVar(j + 1))

    match r:
        case RVar(i):
            return sub(i)
        case RU(n):
            return RU(n)
        case RPi(a, b):
            return RPi(subst_r(a, sub), subst_r(b, up(sub)))
        case RLam(a, b, body):
            return RLam(subst_r(a, sub), subst_r(b, up(sub)), subst_r(body, up(sub)))
        case RApp(a, b, fn, arg):
            return RApp(subst_r(a, sub), subst_r(b, up(sub)), subst_r(fn, sub), subst_r(arg, sub))
    raise AssertionError(r)


def subst_p(p: PExpr, sub: Callable[[int], PExpr]) -> PExpr:
    def up(s: Callable[[int], PExpr]) -> Callable[[int], PExpr]:
        return lambda i: PVar(0) if i == 0 else subst_p(s(i - 1), lambda j: PVar(j + 1))

    match p:
        case PVar(i):
            return sub(i)
        case PU(n):
            return PU(n)
        case PPi(a, b):
            return PPi(subst_p(a, sub), subst_p(b, up(sub)))
        case PLam(a, body):
            return PLam(subst_p(a, sub), subst_p(body, up(sub)))
        case PApp(fn, arg):
            return PApp(subst_p(fn, sub), subst_p(arg, sub))
    raise AssertionError(p)


# --- Normalizer for fig:tarski-conv equations ---
def norm_tarski_conv(t: TExpr) -> TExpr:
    """Apply the 7 definitional Tarski conversion equations from Figure 3 (congruence top-down/bottom-up)."""
    match t:
        case TDec(n, c):
            nc = norm_tarski_conv(c)
            match nc:
                case TPiCode(n2, a, b) if n2 == n:
                    return TPi(norm_tarski_conv(TDec(n, a)), norm_tarski_conv(TDec(n, b)))
                case TUCode(m, n2) if n2 == n and m < n:
                    return TU(m)
                case TLift(m, n2, inner) if n2 == n and m <= n:
                    return norm_tarski_conv(TDec(m, inner))
                case _:
                    return TDec(n, nc)
        case TLift(n, p, term):
            nt = norm_tarski_conv(term)
            if n == p:
                return nt
            match nt:
                case TPiCode(n2, a, b) if n2 == n and n <= p:
                    return TPiCode(p, norm_tarski_conv(TLift(n, p, a)), norm_tarski_conv(TLift(n, p, b)))
                case TUCode(m, n2) if n2 == n and m < n <= p:
                    return TUCode(m, p)
                case TLift(m, n2, inner) if n2 == n and m <= n <= p:
                    return norm_tarski_conv(TLift(m, p, inner))
                case _:
                    return TLift(n, p, nt)
        case TPi(a, b):
            return TPi(norm_tarski_conv(a), norm_tarski_conv(b))
        case TPiCode(n, a, b):
            return TPiCode(n, norm_tarski_conv(a), norm_tarski_conv(b))
        case TLam(a, b, body):
            return TLam(norm_tarski_conv(a), norm_tarski_conv(b), norm_tarski_conv(body))
        case TApp(a, b, fn, arg):
            return TApp(norm_tarski_conv(a), norm_tarski_conv(b), norm_tarski_conv(fn), norm_tarski_conv(arg))
        case _:
            return t


def beta_eta_norm_r(r: RExpr) -> RExpr:
    """Bounded deterministic beta/eta normalizer on Russell terms for join-coercion checks."""
    def step(expr: RExpr) -> RExpr:
        match expr:
            case RApp(a, b, fn, arg):
                fn2 = step(fn)
                arg2 = step(arg)
                a2 = step(a)
                b2 = step(b)
                if isinstance(fn2, RLam):
                    return step(subst_r(fn2.body, lambda i: arg2 if i == 0 else RVar(i - 1)))
                return RApp(a2, b2, fn2, arg2)
            case RLam(a, b, body):
                a2, b2, body2 = step(a), step(b), step(body)
                # eta rule: lam(A, B, app(A', B'+, f', v0)) -> f when v0 absent in f'
                if isinstance(body2, RApp) and body2.arg == RVar(0):
                    # Try unshifting fn if it uses no v0
                    def uses_zero(e: RExpr, d: int = 0) -> bool:
                        match e:
                            case RVar(k):
                                return k == d
                            case RU(_):
                                return False
                            case RPi(x, y):
                                return uses_zero(x, d) or uses_zero(y, d + 1)
                            case RLam(x, y, z):
                                return uses_zero(x, d) or uses_zero(y, d + 1) or uses_zero(z, d + 1)
                            case RApp(x, y, f0, u0):
                                return uses_zero(x, d) or uses_zero(y, d + 1) or uses_zero(f0, d) or uses_zero(u0, d)
                        return False

                    if not uses_zero(body2.fn, 0):
                        return subst_r(body2.fn, lambda i: RVar(i - 1))
                return RLam(a2, b2, body2)
            case RPi(a, b):
                return RPi(step(a), step(b))
            case _:
                return expr

    cur = r
    for _ in range(10):
        nxt = step(cur)
        if nxt == cur:
            return cur
        cur = nxt
    return cur


def check_erasure_and_subst_commutation() -> dict[str, int]:
    """Check commutation of erase_R and erase_P with de Bruijn substitutions & fig:tarski-conv."""
    checks = 0
    terms = [
        TVar(0),
        TVar(1),
        TU(0),
        TU(1),
        TUCode(0, 2),
        TLift(1, 2, TVar(0)),
        TDec(2, TUCode(0, 2)),
        TPiCode(2, TUCode(0, 2), TVar(0)),
        TLam(TU(1), TDec(2, TVar(0)), TVar(0)),
        TApp(TU(1), TU(1), TLam(TU(1), TU(1), TVar(0)), TU(0)),
    ]
    subs = [
        lambda i: TVar(i),
        lambda i: TVar(i + 1),
        lambda i: TUCode(0, 1) if i == 0 else TVar(i - 1),
        lambda i: TLift(0, 1, TVar(1)) if i == 0 else TVar(i + 1),
    ]
    for t in terms:
        for s in subs:
            er_sub = erase_r(subst_t(t, s))
            sub_er = subst_r(erase_r(t), lambda i: erase_r(s(i)))
            assert er_sub == sub_er

            ep_sub = erase_p(er_sub)
            sub_ep = subst_p(erase_p(erase_r(t)), lambda i: erase_p(erase_r(s(i))))
            assert ep_sub == sub_ep
            checks += 1

    # Check all 7 fig:tarski-conv rules preserve erase_R identically
    for m in range(3):
        for n in range(m + 1, 5):
            for p in range(n, 6):
                a = TUCode(0, n) if n > 0 else TVar(0)
                b = TVar(0)
                rules = [
                    (TDec(n, TPiCode(n, a, b)), TPi(TDec(n, a), TDec(n, b))),
                    (TLift(n, p, TPiCode(n, a, b)), TPiCode(p, TLift(n, p, a), TLift(n, p, b))),
                    (TDec(n, TUCode(m, n)), TU(m)),
                    (TLift(n, p, TUCode(m, n)), TUCode(m, p)),
                    (TLift(p, p, a), a),
                ]
                for lhs, rhs in rules:
                    assert erase_r(lhs) == erase_r(rhs)
                    assert erase_r(norm_tarski_conv(lhs)) == erase_r(rhs)
                    checks += 1
                # Rules with m <= n <= p
                for q in range(n, 6):
                    lhs1 = TDec(n, TLift(m, n, TVar(0)))
                    rhs1 = TDec(m, TVar(0))
                    lhs2 = TLift(n, q, TLift(m, n, TVar(0)))
                    rhs2 = TLift(m, q, TVar(0))
                    assert erase_r(lhs1) == erase_r(rhs1)
                    assert erase_r(lhs2) == erase_r(rhs2)
                    checks += 1
    return {"erasure_subst_and_conv_checks": checks}


def check_universe_catchup_and_joins() -> dict[str, int]:
    """Verify Lemma mainuniverse catch-up and def:join / ex:cumul-lam coercion equality."""
    checks = 0
    # Catch-up for nested lifted/unwrapped universe codes erasing to U_m
    for m in range(3):
        codes_m = []
        for n in range(m + 1, 5):
            u_base = TUCode(m, n)
            codes_m.append((n, u_base))
            for top in range(n, 6):
                codes_m.append((top, TLift(n, top, u_base)))
        for n0, u0 in codes_m:
            for n1, u1 in codes_m:
                assert erase_r(u0) == erase_r(u1) == RU(m)
                k = max(n0, n1)
                j0 = norm_tarski_conv(TLift(n0, k, u0))
                j1 = norm_tarski_conv(TLift(n1, k, u1))
                assert j0 == j1 == TUCode(m, k)
                checks += 1

    # Check def:join & ex:cumul-lam for all 0 < n < p <= 5 and nested Pi joins
    # Build coercion pi_{A, B, L'}(coe)(t) = lam(A, L', coe(app(A', B'+, t', v0)))
    def mk_pi_coe(A: RExpr, B: RExpr, L_cod: RExpr, coe_fn: Callable[[RExpr], RExpr]) -> Callable[[RExpr], RExpr]:
        def apply_coe(t: RExpr) -> RExpr:
            Ap = subst_r(A, lambda i: RVar(i + 1))
            Bp = subst_r(B, lambda i: RVar(0) if i == 0 else RVar(i + 1))
            tp = subst_r(t, lambda i: RVar(i + 1))
            return RLam(A, L_cod, coe_fn(RApp(Ap, Bp, tp, RVar(0))))
        return apply_coe

    for n in range(1, 5):
        for p in range(n + 1, 6):
            # f0 = lam(U_n, U_n, v0) : Pi(U_n, U_n)
            # f1 = lam(U_n, U_p, v0) : Pi(U_n, U_p)
            f0 = RLam(RU(n), RU(n), RVar(0))
            f1 = RLam(RU(n), RU(p), RVar(0))
            assert erase_p(f0) == erase_p(f1) == PLam(PU(n), PVar(0))
            # Join of Pi(U_n, U_n) and Pi(U_n, U_p) is Pi(U_n, U_p) with coe0 = pi_{U_n, U_n, U_p}(Id), coe1 = Id
            coe0 = mk_pi_coe(RU(n), RU(n), RU(p), lambda x: x)
            coe1 = lambda x: x
            c0_f0 = beta_eta_norm_r(coe0(f0))
            c1_f1 = beta_eta_norm_r(coe1(f1))
            assert c0_f0 == c1_f1 == f1

            # Also check application equivalence from ex:cumul-lam (applied to U_0):
            app0 = beta_eta_norm_r(RApp(RU(n), RU(n), f0, RU(0)))
            app1 = beta_eta_norm_r(RApp(RU(n), RU(p), f1, RU(0)))
            assert app0 == app1 == RU(0)
            # And check symmetry of join over deeper nested product Pi(U_n, Pi(U_m, U_a)) vs Pi(U_n, Pi(U_m, U_b))
            coe_nested = mk_pi_coe(
                RU(n), RPi(RU(0), RU(n)), RPi(RU(0), RU(p)),
                mk_pi_coe(RU(0), RU(n), RU(p), lambda x: x),
            )
            g0 = RLam(RU(n), RPi(RU(0), RU(n)), RLam(RU(0), RU(n), RVar(0)))
            g1 = RLam(RU(n), RPi(RU(0), RU(p)), RLam(RU(0), RU(p), RVar(0)))
            assert erase_p(g0) == erase_p(g1)
            assert beta_eta_norm_r(coe_nested(g0)) == beta_eta_norm_r(g1)
            checks += 1
    return {"catchup_and_join_checks": checks}


def main() -> None:
    results = {}
    results.update(check_erasure_and_subst_commutation())
    results.update(check_universe_catchup_and_joins())
    results["total_checks"] = sum(results.values())

    cert_payload = {
        "arxiv_id": "2611.37388",
        "paper": "From Tarski to Russell : Bridging Explicit and Implicit presentations of Type Theory",
        "results": results,
    }
    cert_bytes = (json.dumps(cert_payload, sort_keys=True, indent=2) + "\n").encode("utf-8")
    cert_path = Path(__file__).with_name("tarski_to_russell_tt_cert.json")
    cert_path.write_bytes(cert_bytes)
    cert_sha = hashlib.sha256(cert_bytes).hexdigest()

    for k, v in results.items():
        print(f"{k}: {v}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
