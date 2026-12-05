#!/usr/bin/env python3
"""
Zero-float exact neighbourhood-semantics verifier for arXiv:2611.36329
("From Non-normality to Paranormality: Modal Negations in the Logic E", Esha Jain).

Pure Python stdlib (no floats, no external deps).
"""

from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path
from typing import Dict, FrozenSet, Iterable, Set


class NModel:
    """Finite neighbourhood model M = <W, N, V> over finite world labels."""

    def __init__(
        self,
        worlds: Iterable[str],
        neigh: Dict[str, Set[FrozenSet[str]]],
        val: Dict[str, Set[str]],
    ) -> None:
        self.worlds: FrozenSet[str] = frozenset(worlds)
        self.neigh = {w: frozenset(neigh.get(w, set())) for w in self.worlds}
        self.val = {k: frozenset(v) for k, v in val.items()}

    def tset_var(self, name: str) -> FrozenSet[str]:
        return self.val.get(name, frozenset())

    def comp(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return self.worlds - xs

    def box(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return frozenset(w for w in self.worlds if xs in self.neigh[w])

    def dia(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        cxs = self.comp(xs)
        return frozenset(w for w in self.worlds if cxs not in self.neigh[w])

    def neg_b(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return self.comp(self.box(xs))

    def neg_d(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return self.comp(self.dia(xs))

    def imp(self, a: FrozenSet[str], b: FrozenSet[str]) -> FrozenSet[str]:
        return self.comp(a) | b

    def circ_b(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return self.imp(xs, self.box(xs))

    def circ_d(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return self.imp(xs, self.dia(xs))

    def star_b(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return self.imp(self.box(xs), xs)

    def star_d(self, xs: FrozenSet[str]) -> FrozenSet[str]:
        return self.imp(self.dia(xs), xs)


def is_monotonic_frame(worlds: FrozenSet[str], neigh: Dict[str, FrozenSet[FrozenSet[str]]]) -> bool:
    for w in worlds:
        nw = neigh[w]
        for x in nw:
            for y_mask in range(1 << len(worlds)):
                # Enumerate all supersets of x
                pass
        # Direct superset check over power set
        all_subs = [frozenset(c) for k in range(len(worlds) + 1) for c in itertools.combinations(worlds, k)]
        for x in nw:
            for y in all_subs:
                if x <= y and y not in nw:
                    return False
    return True


def is_c_closed_frame(worlds: FrozenSet[str], neigh: Dict[str, FrozenSet[FrozenSet[str]]]) -> bool:
    for w in worlds:
        nw = neigh[w]
        for x in nw:
            for y in nw:
                if (x & y) not in nw:
                    return False
    return True


def verify_paper_models() -> int:
    checks = 0
    W3 = ("w", "s", "t")

    # 1. Theorem thm:ecq fails (lines 259-263)
    m_ecq = NModel(W3, {"w": {frozenset({"w", "s"}), frozenset({"s", "t"})}}, {"p": {"w"}, "q": {"s"}})
    tp, tq = m_ecq.tset_var("p"), m_ecq.tset_var("q")
    assert "w" in tp and "w" in m_ecq.neg_b(tp) and "w" in m_ecq.neg_d(tp) and "w" not in tq
    # Also check Dia(~p) == neg_B(p) and Box(~p) == neg_D(p)
    assert m_ecq.dia(m_ecq.comp(tp)) == m_ecq.neg_b(tp)
    assert m_ecq.box(m_ecq.comp(tp)) == m_ecq.neg_d(tp)
    checks += 3

    # 2. Theorem thm:lem fails (lines 274-278)
    m_lem = NModel(W3, {"w": {frozenset({"w", "s"}), frozenset({"s", "t"})}}, {"p": {"s", "t"}})
    tp2 = m_lem.tset_var("p")
    assert "w" not in tp2 and "w" not in m_lem.neg_b(tp2) and "w" not in m_lem.neg_d(tp2)
    checks += 2

    # 3. Lemma lem:decent neg on 1-world frame (lines 285-338)
    m_1w = NModel(("w",), {"w": {frozenset({"w"})}}, {"p": {"w"}})
    for subset in (frozenset(), frozenset({"w"})):
        assert m_1w.neg_b(subset) == m_1w.comp(subset)
        assert m_1w.neg_d(subset) == m_1w.comp(subset)
        cur_b, cur_d = subset, subset
        for n in range(12):
            nxt_b = m_1w.neg_b(cur_b)
            nxt_d = m_1w.neg_d(cur_d)
            assert nxt_b != cur_b and nxt_d != cur_d
            cur_b, cur_d = nxt_b, nxt_d
            checks += 1
        checks += 2

    # 4. Theorem thm:contra rule failure in E (lines 386-391)
    m_c1 = NModel(("w", "s"), {"w": {frozenset({"w"})}}, {"p": {"w", "s"}, "q": {"w"}})
    cp1, cq1 = m_c1.tset_var("p"), m_c1.tset_var("q")
    assert "w" in m_c1.neg_b(cp1) and "w" not in m_c1.neg_b(cp1 & cq1)

    m_c2 = NModel(W3, {"w": {frozenset({"s", "t"})}}, {"p": {"w"}, "q": {"s"}})
    cp2, cq2 = m_c2.tset_var("p"), m_c2.tset_var("q")
    assert "w" in m_c2.neg_d(cp2) and "w" not in m_c2.neg_d(cp2 & cq2)
    checks += 2

    # 5. Theorem thm:demorgan failure in E (lines 417-427)
    nw_dm = {
        "w": {frozenset({"w", "t"}), frozenset({"w", "s"})},
        "s": {frozenset({"s"})},
        "t": {frozenset({"t"})},
    }
    vals_dm = [
        ({"p": {"w"}, "q": {"s"}}, "neg_b", "and_imp_or"),
        ({"p": {"s"}, "q": {"t"}}, "neg_d", "and_imp_or"),
        ({"p": {"w", "s"}, "q": {"w", "t"}}, "neg_b", "conj_imp_disj"),
        ({"p": {"w", "s"}, "q": {"s", "t"}}, "neg_d", "conj_imp_disj"),
    ]
    for vdict, op_name, mode in vals_dm:
        mm = NModel(W3, nw_dm, vdict)
        vp, vq = mm.tset_var("p"), mm.tset_var("q")
        op = mm.neg_b if op_name == "neg_b" else mm.neg_d
        if mode == "and_imp_or":
            lhs = op(vp) & op(vq)
            rhs = op(vp | vq)
            assert "w" in lhs and "w" not in rhs
        else:
            lhs = op(vp & vq)
            rhs = op(vp) | op(vq)
            assert "w" in lhs and "w" not in rhs
        checks += 1

    # 6. Lemma lem:lfi nb nd condition (lines 497-504)
    nw_2 = {"w": {frozenset({"w"})}, "s": {frozenset({"s"})}}
    m_lfi1 = NModel(("w", "s"), nw_2, {"p": {"w"}, "q": {"s"}})
    lp1, lq1 = m_lfi1.tset_var("p"), m_lfi1.tset_var("q")
    assert "w" in m_lfi1.circ_b(lp1) and "w" in lp1 and "w" not in lq1
    assert "w" in m_lfi1.circ_d(lp1)

    m_lfi2 = NModel(("w", "s"), nw_2, {"p": {"s"}, "q": {"s"}})
    lp2, lq2 = m_lfi2.tset_var("p"), m_lfi2.tset_var("q")
    assert "w" in m_lfi2.circ_b(lp2) and "w" in m_lfi2.neg_b(lp2) and "w" not in lq2
    assert "w" in m_lfi2.circ_d(lp2) and "w" in m_lfi2.neg_d(lp2)
    checks += 4

    # 7. Lemma lem:lfu nb nd condition (lines 530-536)
    m_lfu1 = NModel(("w", "s"), {"w": {frozenset({"w"})}}, {"p": {"s"}})
    up1 = m_lfu1.tset_var("p")
    assert "w" in m_lfu1.star_b(up1) and "w" in m_lfu1.star_d(up1) and "w" not in up1

    m_lfu2 = NModel(("w", "s"), {"w": {frozenset({"w"})}}, {"p": {"w"}})
    up2 = m_lfu2.tset_var("p")
    assert "w" in m_lfu2.star_b(up2) and "w" in m_lfu2.star_d(up2)
    assert "w" not in m_lfu2.neg_b(up2) and "w" not in m_lfu2.neg_d(up2)
    checks += 4
    return checks


def verify_exhaustive_two_world_frames() -> int:
    """
    Exhaustively check ALL 2^4 = 16 neighbourhood collections at w0 on W = {w0, w1},
    testing LFI/LFU validity rules in E and all De Morgan/Contraposition laws in EM and EMC.
    """
    checks = 0
    W2 = frozenset({"0", "1"})
    all_subsets = [
        frozenset(),
        frozenset({"0"}),
        frozenset({"1"}),
        frozenset({"0", "1"}),
    ]
    all_neigh_sets = [
        frozenset(s for idx, s in enumerate(all_subsets) if (mask >> idx) & 1)
        for mask in range(16)
    ]

    em_contra_fails = 0
    emc_bd_equiv_fails = 0
    emc_reverse_fails = 0
    lfi_explosion_fails = 0
    lfu_det_fails = 0

    for n0 in all_neigh_sets:
        neigh = {"0": n0, "1": n0}
        mono = is_monotonic_frame(W2, neigh)
        cclosed = is_c_closed_frame(W2, neigh)
        for a_set in all_subsets:
            for b_set in all_subsets:
                mm = NModel(W2, neigh, {"p": a_set, "q": b_set})
                # Check LFI explosion & LFU determinedness across all 256 (n0, a, b) tuples
                if ("0" in mm.circ_b(a_set) and "0" in a_set and "0" in mm.neg_b(a_set)):
                    lfi_explosion_fails += 1
                if ("0" in mm.circ_d(a_set) and "0" in a_set and "0" in mm.neg_d(a_set)):
                    lfi_explosion_fails += 1
                if ("0" in mm.star_b(a_set) and "0" not in (a_set | mm.neg_b(a_set))):
                    lfu_det_fails += 1
                if ("0" in mm.star_d(a_set) and "0" not in (a_set | mm.neg_d(a_set))):
                    lfu_det_fails += 1

                if mono:
                    # Global contraposition under inclusion a_set <= b_set
                    if a_set <= b_set:
                        if "0" in mm.neg_b(b_set) and "0" not in mm.neg_b(a_set):
                            em_contra_fails += 1
                        if "0" in mm.neg_d(b_set) and "0" not in mm.neg_d(a_set):
                            em_contra_fails += 1
                    # EM De Morgan half: ~(a /\ b) <- (~a \/ ~b) and ~(a \/ b) -> (~a /\ ~b)
                    for op in (mm.neg_b, mm.neg_d):
                        if "0" in (op(a_set) | op(b_set)) and "0" not in op(a_set & b_set):
                            em_contra_fails += 1
                        if "0" in op(a_set | b_set) and "0" not in (op(a_set) & op(b_set)):
                            em_contra_fails += 1

                if mono and cclosed:
                    # EMC restores neg_B(a/\b) <-> (neg_B a \/ neg_B b) & neg_D(a\/b) <-> (neg_D a /\ neg_D b)
                    if ("0" in mm.neg_b(a_set & b_set)) != ("0" in (mm.neg_b(a_set) | mm.neg_b(b_set))):
                        emc_bd_equiv_fails += 1
                    if ("0" in mm.neg_d(a_set | b_set)) != ("0" in (mm.neg_d(a_set) & mm.neg_d(b_set))):
                        emc_bd_equiv_fails += 1
                    # Track that converse De Morgan laws STILL fail even in EMC
                    if "0" in (mm.neg_b(a_set) & mm.neg_b(b_set)) and "0" not in mm.neg_b(a_set | b_set):
                        emc_reverse_fails += 1
                    if "0" in mm.neg_d(a_set & b_set) and "0" not in (mm.neg_d(a_set) | mm.neg_d(b_set)):
                        emc_reverse_fails += 1
                checks += 1

    assert lfi_explosion_fails == 0
    assert lfu_det_fails == 0
    assert em_contra_fails == 0
    assert emc_bd_equiv_fails == 0
    assert emc_reverse_fails > 0
    return checks + 5


def main() -> None:
    paper_checks = verify_paper_models()
    exh_checks = verify_exhaustive_two_world_frames()
    total = paper_checks + exh_checks
    summary = {
        "arxiv_id": "2611.36329",
        "title": "From Non-normality to Paranormality: Modal Negations in the Logic E",
        "author": "Esha Jain",
        "paper_model_checks": paper_checks,
        "exhaustive_2world_checks": exh_checks,
        "total_checks": total,
        "status": "ALL PASS",
    }
    out_path = Path(__file__).with_name("paranormal_modal_logic_e_cert.json")
    raw = (json.dumps(summary, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw)
    cert_sha = hashlib.sha256(raw).hexdigest()
    print(f"paper_model_checks: {paper_checks}")
    print(f"exhaustive_2world_checks: {exh_checks}")
    print(f"total_checks: {total}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
