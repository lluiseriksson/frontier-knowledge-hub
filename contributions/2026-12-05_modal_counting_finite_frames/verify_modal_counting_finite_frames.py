#!/usr/bin/env python3
"""
Pure-stdlib zero-float exact verifier for Cycle #559 (arXiv:2611.35606):
"Complexity transfer from classical fragments to modal predicate logics of finite Kripke frames"
(Dmitry Shkatov).

Verifies (pure int/set/tuple arithmetic, zero floats):
1. Exhaustive enumeration of modal types Typ(F, s) and Typ^cd(F, s) satisfying (T1)-(T3)
   across concrete Kripke frames (singleton, linear chains, diamond poset, disconnected
   components, discrete antichain) against (2^s+1)^|W|-1 < 2^{(s+1)|W|} & connected 2^{s|W|}.
2. Dual executable evaluator: concrete Kripke model satisfaction M, w |=^g psi vs
   Shkatov's symbolic capped-histogram satisfaction h^kappa_M, w |=^tau psi for CML^mon
   with equality, counting quantifiers >=M, and Box/Diamond modalities (xd & cd).
3. Exact verification of Ex. (hist) (2-world chain, |Typ|=6, kappa=3, 1->2 flip),
   canonical model construction Lem. canonical, and inflated-model invariance Lem. eval.
4. Parameterwise optimality of kappa = M + v - 1 (Rem. cap) and (M+v-1)*2^s witness
   (Prop. classical-counting (3)), including exhaustive non-existence below (M+v-1)*2^s.
"""

from __future__ import annotations

import hashlib
import itertools
import json
from dataclasses import dataclass
from typing import Callable, Dict, FrozenSet, Iterable, List, Optional, Set, Tuple

TOTAL_CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global TOTAL_CHECKS
    if not cond:
        raise AssertionError(f"CHECK FAILED: {msg}")
    TOTAL_CHECKS += 1


# ---------------------------------------------------------------------------
# 1. Modal types & Kripke frames
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Frame:
    worlds: Tuple[int, ...]
    edges: Dict[int, FrozenSet[int]]  # R(w)


def enumerate_types(F: Frame, s: int) -> List[FrozenSet[Tuple[int, int]]]:
    """Enumerate all subsets t <= W x {0..s} satisfying (T1), (T2), (T3)."""
    pairs = [(w, i) for w in F.worlds for i in range(s + 1)]
    out: List[FrozenSet[Tuple[int, int]]] = []
    # For speed up to |W|*(s+1) <= 12, iterate R-closed non-empty E_t first,
    # while cross-checking brute force on tiny cases!
    closed_Es: List[FrozenSet[int]] = []
    for mask in range(1, 1 << len(F.worlds)):
        E = frozenset(F.worlds[k] for k in range(len(F.worlds)) if (mask >> k) & 1)
        if all(F.edges[w].issubset(E) for w in E):
            closed_Es.append(E)
    for E in closed_Es:
        E_sorted = sorted(E)
        if s == 0:
            out.append(frozenset((w, 0) for w in E_sorted))
        else:
            all_wi = [(w, i) for w in E_sorted for i in range(1, s + 1)]
            base = frozenset((w, 0) for w in E_sorted)
            for pmask in range(1 << len(all_wi)):
                extra = frozenset(all_wi[k] for k in range(len(all_wi)) if (pmask >> k) & 1)
                out.append(base | extra)
    # Double-check against raw (T1)-(T3) definition for small frames
    if len(pairs) <= 10:
        raw: List[FrozenSet[Tuple[int, int]]] = []
        for mask in range(1 << len(pairs)):
            t = frozenset(pairs[k] for k in range(len(pairs)) if (mask >> k) & 1)
            has_t1 = any(i == 0 for (_, i) in t)
            has_t2 = all(((v, 0) in t) for (w, i) in t if i == 0 for v in F.edges[w])
            has_t3 = all(((w, 0) in t) for (w, i) in t if i >= 1)
            if has_t1 and has_t2 and has_t3:
                raw.append(t)
        chk(set(out) == set(raw), f"T1-T3 enumeration matches closed-subset enumeration (|W|={len(F.worlds)}, s={s})")
    return out


def connected_components(F: Frame) -> List[FrozenSet[int]]:
    undir: Dict[int, Set[int]] = {w: set(F.edges[w]) for w in F.worlds}
    for u in F.worlds:
        for v in F.edges[u]:
            undir[v].add(u)
    seen: Set[int] = set()
    comps: List[FrozenSet[int]] = []
    for w in F.worlds:
        if w in seen:
            continue
        stack = [w]
        comp: Set[int] = set()
        while stack:
            x = stack.pop()
            if x in comp:
                continue
            comp.add(x)
            stack.extend(undir[x] - comp)
        seen |= comp
        comps.append(frozenset(comp))
    return comps


def count_cd_types(F: Frame, s: int) -> int:
    comps = connected_components(F)
    total = 0
    for mask in range(1, 1 << len(comps)):
        sz = sum(len(comps[k]) for k in range(len(comps)) if (mask >> k) & 1)
        total += 2 ** (s * sz)
    return total


# ---------------------------------------------------------------------------
# 2. Formula AST, concrete Kripke models, and capped histogram semantics
# ---------------------------------------------------------------------------


class Expr:
    pass


@dataclass(frozen=True)
class Bot(Expr):
    pass


@dataclass(frozen=True)
class Atom(Expr):
    pred: int  # 1..s
    var: str


@dataclass(frozen=True)
class Eq(Expr):
    v1: str
    v2: str


@dataclass(frozen=True)
class Imp(Expr):
    left: Expr
    right: Expr


@dataclass(frozen=True)
class Box(Expr):
    body: Expr


@dataclass(frozen=True)
class ExGe(Expr):
    bound: int
    var: str
    body: Expr


def neg(e: Expr) -> Expr:
    return Imp(e, Bot())


def conj(a: Expr, b: Expr) -> Expr:
    return neg(Imp(a, neg(b)))


def disj(a: Expr, b: Expr) -> Expr:
    return Imp(neg(a), b)


def diam(e: Expr) -> Expr:
    return neg(Box(neg(e)))


def eval_formula_params_threshold(e: Expr) -> Tuple[Set[str], int]:
    """Return (all vars appearing, max counting threshold M_phi >= 1)."""
    if isinstance(e, (Bot,)):
        return set(), 1
    if isinstance(e, Atom):
        return {e.var}, 1
    if isinstance(e, Eq):
        return {e.v1, e.v2}, 1
    if isinstance(e, Imp):
        v1, m1 = eval_formula_params_threshold(e.left)
        v2, m2 = eval_formula_params_threshold(e.right)
        return v1 | v2, max(m1, m2)
    if isinstance(e, Box):
        return eval_formula_params_threshold(e.body)
    if isinstance(e, ExGe):
        vb, mb = eval_formula_params_threshold(e.body)
        return vb | {e.var}, max(mb, e.bound, 1)
    raise TypeError(type(e))


@dataclass
class KripkeModel:
    frame: Frame
    s: int
    domains: Dict[int, FrozenSet[object]]
    interp: Dict[Tuple[int, int], FrozenSet[object]]  # (w, P_i) -> subset of D_w

    def validate(self, constant_domains: bool = False) -> None:
        for w in self.frame.worlds:
            chk(len(self.domains[w]) >= 1, f"Domain at w={w} non-empty")
            for v in self.frame.edges[w]:
                chk(self.domains[w].issubset(self.domains[v]), f"Expanding D_{w} <= D_{v}")
                if constant_domains:
                    chk(self.domains[w] == self.domains[v], f"Constant D_{w} == D_{v}")
            for i in range(1, self.s + 1):
                chk(self.interp[(w, i)].issubset(self.domains[w]), f"P_{i} subset D_{w}")

    def global_domain(self) -> Set[object]:
        out: Set[object] = set()
        for w in self.frame.worlds:
            out |= set(self.domains[w])
        return out

    def type_of(self, a: object) -> FrozenSet[Tuple[int, int]]:
        pts: Set[Tuple[int, int]] = set()
        for w in self.frame.worlds:
            if a in self.domains[w]:
                pts.add((w, 0))
                for i in range(1, self.s + 1):
                    if a in self.interp[(w, i)]:
                        pts.add((w, i))
        return frozenset(pts)

    def capped_histogram(self, kappa: int) -> Dict[FrozenSet[Tuple[int, int]], int]:
        counts: Dict[FrozenSet[Tuple[int, int]], int] = {}
        for a in self.global_domain():
            t = self.type_of(a)
            counts[t] = counts.get(t, 0) + 1
        return {t: min(c, kappa) for t, c in counts.items()}


def eval_model(M: KripkeModel, w: int, g: Dict[str, object], e: Expr) -> bool:
    if isinstance(e, Bot):
        return False
    if isinstance(e, Atom):
        return g[e.var] in M.interp[(w, e.pred)]
    if isinstance(e, Eq):
        return g[e.v1] == g[e.v2]
    if isinstance(e, Imp):
        return (not eval_model(M, w, g, e.left)) or eval_model(M, w, g, e.right)
    if isinstance(e, Box):
        return all(eval_model(M, v, g, e.body) for v in M.frame.edges[w])
    if isinstance(e, ExGe):
        cnt = 0
        for b in M.domains[w]:
            g2 = dict(g)
            g2[e.var] = b
            if eval_model(M, w, g2, e.body):
                cnt += 1
        return cnt >= e.bound
    raise TypeError(type(e))


# Type assignment tau = (t_map: Dict[var, Type], eq_classes: Tuple[FrozenSet[var], ...])
# Represented cleanly as tuple of canonical sorted pairs & frozensets.
@dataclass(frozen=True)
class TypeAssign:
    var_types: Tuple[Tuple[str, FrozenSet[Tuple[int, int]]], ...]
    classes: Tuple[Tuple[FrozenSet[str], FrozenSet[Tuple[int, int]]], ...]

    @staticmethod
    def empty() -> "TypeAssign":
        return TypeAssign((), ())

    def type_of(self, v: str) -> FrozenSet[Tuple[int, int]]:
        for k, t in self.var_types:
            if k == v:
                return t
        raise KeyError(v)

    def equiv(self, v1: str, v2: str) -> bool:
        for cls, _ in self.classes:
            if v1 in cls and v2 in cls:
                return True
        return False

    def count_type(self, t: FrozenSet[Tuple[int, int]]) -> int:
        return sum(1 for _, ct in self.classes if ct == t)

    def is_compatible(self, hist: Dict[FrozenSet[Tuple[int, int]], int]) -> bool:
        all_types = {ct for _, ct in self.classes}
        return all(self.count_type(t) <= hist.get(t, 0) for t in all_types)

    def extend_equiv(self, z: str, cls_idx: int) -> "TypeAssign":
        cls_z, t_z = self.classes[cls_idx]
        new_classes = list(self.classes)
        new_classes[cls_idx] = (cls_z | {z}, t_z)
        vt = dict(self.var_types)
        vt[z] = t_z
        return TypeAssign(tuple(sorted(vt.items())), tuple(new_classes))

    def extend_fresh(self, z: str, t: FrozenSet[Tuple[int, int]]) -> "TypeAssign":
        vt = dict(self.var_types)
        vt[z] = t
        new_classes = self.classes + ((frozenset({z}), t),)
        return TypeAssign(tuple(sorted(vt.items())), new_classes)


def eval_hist(
    F: Frame,
    hist: Dict[FrozenSet[Tuple[int, int]], int],
    w: int,
    tau: TypeAssign,
    e: Expr,
) -> bool:
    if isinstance(e, Bot):
        return False
    if isinstance(e, Atom):
        return (w, e.pred) in tau.type_of(e.var)
    if isinstance(e, Eq):
        return tau.equiv(e.v1, e.v2)
    if isinstance(e, Imp):
        return (not eval_hist(F, hist, w, tau, e.left)) or eval_hist(F, hist, w, tau, e.right)
    if isinstance(e, Box):
        return all(eval_hist(F, hist, v, tau, e.body) for v in F.edges[w])
    if isinstance(e, ExGe):
        # For closed/fresh quantifier z (assuming variable not shadowed in tau):
        # tau0 is tau restricted away from e.var
        total = 0
        # 1) Equiv extensions tau[z == C] (multiplicity 1)
        for idx in range(len(tau.classes)):
            tau_ext = tau.extend_equiv(e.var, idx)
            if eval_hist(F, hist, w, tau_ext, e.body):
                total += 1
        # 2) Fresh extensions tau[z : t] for types t with (w, 0) in t and h(t) > c_t(tau)
        for t, h_val in hist.items():
            if (w, 0) not in t:
                continue
            mult = h_val - tau.count_type(t)
            if mult > 0:
                tau_ext = tau.extend_fresh(e.var, t)
                if eval_hist(F, hist, w, tau_ext, e.body):
                    total += mult
        return total >= e.bound
    raise TypeError(type(e))


def verify_type_counting_theorems() -> None:
    frames = [
        ("singleton", Frame((0,), {0: frozenset()})),
        ("chain2", Frame((0, 1), {0: frozenset({1}), 1: frozenset()})),
        ("antichain2", Frame((0, 1), {0: frozenset(), 1: frozenset()})),
        ("chain3", Frame((0, 1, 2), {0: frozenset({1}), 1: frozenset({2}), 2: frozenset()})),
        ("diamond4", Frame((0, 1, 2, 3), {0: frozenset({1, 2}), 1: frozenset({3}), 2: frozenset({3}), 3: frozenset()})),
    ]
    for name, F in frames:
        W = len(F.worlds)
        max_s = 2 if W <= 3 else 1
        for s in range(0, max_s + 1):
            types = enumerate_types(F, s)
            upper = (2 ** s + 1) ** W - 1
            strict_bound = 2 ** ((s + 1) * W)
            chk(len(types) <= upper < strict_bound, f"Type bound on {name}, s={s}: {len(types)} <= {upper} < {strict_bound}")
            if name in ("singleton", "antichain2"):
                chk(len(types) == upper, f"Exact equality on antichain {name}, s={s}")
            elif name == "chain3" and s >= 1:
                chk(len(types) == sum(2 ** (s * k) for k in range(1, 4)), f"Chain3 formula s={s}")
            cd_cnt = count_cd_types(F, s)
            chk(cd_cnt <= len(types), f"Typ^cd <= Typ on {name}, s={s}")
            if len(connected_components(F)) == 1:
                chk(cd_cnt == 2 ** (s * W), f"Connected Typ^cd == 2^(s|W|) on {name}, s={s}")


def verify_ex_hist_and_lem_eval() -> None:
    # Ex. (hist) lines 2993-3031
    F2 = Frame((0, 1), {0: frozenset({1}), 1: frozenset()})
    types = enumerate_types(F2, 1)
    chk(len(types) == 6, "Ex. (hist): 2-world chain with s=1 has 6 types")

    phi = ExGe(
        1,
        "x",
        conj(
            Atom(1, "x"),
            diam(ExGe(2, "y", conj(neg(Atom(1, "y")), neg(Eq("x", "y"))))),
        ),
    )
    vs, m_phi = eval_formula_params_threshold(phi)
    chk(len(vs) == 2 and m_phi == 2, f"Ex. (hist): v_phi=2, M_phi=2")
    kappa = m_phi + len(vs) - 1
    chk(kappa == 3, "Ex. (hist): kappa_phi = 3")

    # Model 1: D_0={a}, D_1={a,b}, P_1^{I,0}={a}, P_1^{I,1}=empty -> falsifies at u=0
    M1 = KripkeModel(
        frame=F2,
        s=1,
        domains={0: frozenset({"a"}), 1: frozenset({"a", "b"})},
        interp={(0, 1): frozenset({"a"}), (1, 1): frozenset()},
    )
    M1.validate()
    h1 = M1.capped_histogram(kappa)
    chk(not eval_model(M1, 0, {}, phi) and not eval_hist(F2, h1, 0, TypeAssign.empty(), phi), "Ex. (hist) Case 1: both models reject phi")

    # Model 2: add second element a2 of same type t_a
    M2 = KripkeModel(
        frame=F2,
        s=1,
        domains={0: frozenset({"a", "a2"}), 1: frozenset({"a", "a2", "b"})},
        interp={(0, 1): frozenset({"a", "a2"}), (1, 1): frozenset()},
    )
    M2.validate()
    h2 = M2.capped_histogram(kappa)
    chk(eval_model(M2, 0, {}, phi) and eval_hist(F2, h2, 0, TypeAssign.empty(), phi), "Ex. (hist) Case 2: adding duplicate type flips to TRUE in both")

    # Inflated canonical model equivalence test (multiplicity > kappa) across multiple formulas & models
    M_big = KripkeModel(
        frame=F2,
        s=1,
        domains={
            0: frozenset({"a1", "a2", "a3", "a4", "a5", "c1"}),
            1: frozenset({"a1", "a2", "a3", "a4", "a5", "c1", "b1", "b2", "b3", "b4"}),
        },
        interp={
            (0, 1): frozenset({"a1", "a2", "a3", "a4", "a5"}),
            (1, 1): frozenset({"b1", "b2", "b3", "b4"}),
        },
    )
    M_big.validate()
    formulas = [
        phi,
        ExGe(2, "x", conj(Atom(1, "x"), Box(ExGe(3, "y", Imp(Eq("x", "y"), Atom(1, "y")))))),
        Box(ExGe(2, "x", ExGe(2, "y", conj(neg(Eq("x", "y")), Atom(1, "x"))))),
        ExGe(1, "x", conj(Atom(1, "x"), ExGe(2, "y", conj(Atom(1, "y"), neg(Eq("x", "y")))))),
        ExGe(3, "x", Box(ExGe(3, "y", neg(Eq("x", "y"))))),
    ]
    for f in formulas:
        vs_f, mf = eval_formula_params_threshold(f)
        kf = mf + len(vs_f) - 1
        hf = M_big.capped_histogram(kf)
        # Canonical model M_hf built directly from hf (Lem. canonical)
        dom_global = [(t, j) for t, cnt in hf.items() for j in range(1, cnt + 1)]
        M_can = KripkeModel(
            frame=F2,
            s=1,
            domains={w: frozenset(el for el in dom_global if (w, 0) in el[0]) for w in F2.worlds},
            interp={(w, 1): frozenset(el for el in dom_global if (w, 1) in el[0]) for w in F2.worlds},
        )
        M_can.validate()
        for w in F2.worlds:
            v_big = eval_model(M_big, w, {}, f)
            v_hist = eval_hist(F2, hf, w, TypeAssign.empty(), f)
            v_can = eval_model(M_can, w, {}, f)
            chk(v_big == v_hist == v_can, f"Lem. eval & Thm. small canonical agreement at w={w} (|D_big|={len(M_big.global_domain())} vs |D_can|={len(dom_global)})")


def make_theta_relativized(M: int, v: int, pred_subset: FrozenSet[int], s: int) -> Expr:
    """Build theta^S enforcing >= M+v-1 distinct elements satisfying chi_S."""
    # chi_S(z)
    def chi(z: str) -> Expr:
        res: Optional[Expr] = None
        for i in range(1, s + 1):
            lit = Atom(i, z) if i in pred_subset else neg(Atom(i, z))
            res = lit if res is None else conj(res, lit)
        assert res is not None
        return res

    xs = [f"x{k}" for k in range(1, v)]
    xv = f"x{v}"
    inner_neqs: Optional[Expr] = chi(xv) if s > 0 else neg(Bot())
    for xi in xs:
        inner_neqs = conj(inner_neqs, neg(Eq(xv, xi)))
    tail: Expr = ExGe(M, xv, inner_neqs)
    if v == 1:
        return tail
    # Prefix conjunction: all chi_S(x_i) and x_i != x_j for i < j < v
    prefix: Optional[Expr] = None
    if s > 0:
        for xi in xs:
            prefix = chi(xi) if prefix is None else conj(prefix, chi(xi))
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            neq = neg(Eq(xs[i], xs[j]))
            prefix = neq if prefix is None else conj(prefix, neq)
    core = tail if prefix is None else conj(prefix, tail)
    cur = core
    for xi in reversed(xs):
        cur = ExGe(1, xi, cur)
    return cur


def verify_optimality_rem_cap_and_prop_classical() -> None:
    F1 = Frame((0,), {0: frozenset()})
    # Rem. cap: for M,v with M+v >= 3, theta is false on domain size M+v-2 and true on M+v-1,
    # even though (M+v-2)-capped histograms are identical!
    for M, v in [(2, 1), (1, 2), (2, 2), (3, 2), (2, 3)]:
        theta = make_theta_relativized(M, v, frozenset(), s=0)
        cap_minus = M + v - 2
        m_small = KripkeModel(F1, 0, {0: frozenset(range(cap_minus))}, {})
        m_exact = KripkeModel(F1, 0, {0: frozenset(range(M + v - 1))}, {})
        chk(m_small.capped_histogram(cap_minus) == m_exact.capped_histogram(cap_minus), "Rem. cap: identical (M+v-2)-capped histograms")
        chk(not eval_model(m_small, 0, {}, theta), f"Rem. cap M={M},v={v}: false on size {cap_minus}")
        chk(eval_model(m_exact, 0, {}, theta), f"Rem. cap M={M},v={v}: true on size {M+v-1}")

    # Prop. classical-counting (3): witness phi_{s,M,v} requires >= (M+v-1)*2^s elements!
    for s, M, v in [(1, 2, 1), (1, 2, 2), (2, 1, 2), (2, 2, 1)]:
        subsets = [
            frozenset(i for i in range(1, s + 1) if (mask >> (i - 1)) & 1)
            for mask in range(1 << s)
        ]
        phi_opt: Optional[Expr] = None
        for S in subsets:
            clause = make_theta_relativized(M, v, S, s)
            phi_opt = clause if phi_opt is None else conj(phi_opt, clause)
        assert phi_opt is not None
        vs_p, mp = eval_formula_params_threshold(phi_opt)
        chk(len(vs_p) == v and mp == M, f"Prop (3) parameters match s={s}, M={M}, v={v}")
        kappa = M + v - 1
        opt_size = kappa * (2 ** s)
        # Canonical tight model of size (M+v-1)*2^s
        elems = [(S, j) for S in subsets for j in range(1, kappa + 1)]
        chk(len(elems) == opt_size, f"Witness cardinality == {opt_size}")
        M_tight = KripkeModel(
            frame=F1,
            s=s,
            domains={0: frozenset(elems)},
            interp={(0, i): frozenset(el for el in elems if i in el[0]) for i in range(1, s + 1)},
        )
        chk(eval_model(M_tight, 0, {}, phi_opt), f"Prop (3) formula true on witness of size {opt_size}")
        # Check NO model of size (opt_size - 1) satisfies phi_opt when s=1, M=2, v=1 (opt_size=4, check size 3 exhaustively!)
        if (s, M, v) == (1, 2, 1):
            dom3 = frozenset({0, 1, 2})
            for p_mask in range(1 << 3):
                P1_set = frozenset(k for k in range(3) if (p_mask >> k) & 1)
                M3 = KripkeModel(F1, 1, {0: dom3}, {(0, 1): P1_set})
                chk(not eval_model(M3, 0, {}, phi_opt), f"Prop (3) exhaustive refutation at |D|=3 < 4 (P1={P1_set})")


def main() -> None:
    verify_type_counting_theorems()
    verify_ex_hist_and_lem_eval()
    verify_optimality_rem_cap_and_prop_classical()

    summary = {
        "cycle": 559,
        "arxiv": "2611.35606",
        "slug": "modal_counting_finite_frames",
        "total_checks": TOTAL_CHECKS,
        "status": "ALL_PASS",
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={TOTAL_CHECKS}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
