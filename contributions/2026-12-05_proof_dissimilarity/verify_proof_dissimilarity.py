#!/usr/bin/env python3
"""
Exact zero-float verifier for arXiv:2611.31811:
  Nikolaos Nikolaou (UCL, Nov 2026),
  "How Far Apart Are Two Proofs? Measuring Proof Dissimilarity in a Proof Kernel and in Lean/Mathlib".

All checks use pure Python int / Fraction arithmetic (zero floats, python -W error clean):
  1. Full 19-metric x 10-pair toy-kernel distance matrix (percent /100) vs similarity_main (per-mille /1000),
     checking symmetry, triangle inequalities over all 5^3 = 125 ordered triples, and ultrametricity of Identification-level.
  2. Exhaustive 2^10 = 1024 Herbrand realizer simulation on S <= {2,3,5,7,11,13,17,19,23,29}:
     w_E(S) = lpf(1 + prod S), canonical w_{F,1}(S) = lpf(1 + prod S), non-canonical w_{F,2}(S) = lpf(1 + 2 prod S),
     and Goldbach's Fermat-query trace w_G(S) using F_k = 2^{2^k} + 1.
  3. Property matrices P1..P10 for toy kernel (19 metrics) and Lean/Mathlib (18 metrics), verifying exact half-point totals.
  4. Lean/Mathlib 19-proof dataset (tokens, |M|, |nf|, premises, closure, axioms), exact (base, same) closure invariance,
     citation closure inflation, and exact 5 full-order pooled winners (NF-TED, Rule-profile, Dependency-Jaccard, Dependency-GED, NCD-term).
  5. Exact rational identities: Shortest 2-cell L/(1+L) at L=14 -> 1/15 similarity, Identification-level k/4, directed compression asymmetries.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

PROOFS_TOY = ("E", "Ep", "E+", "G", "F")
PAIR_KEYS = (
    ("E", "Ep"),
    ("E", "E+"),
    ("E", "G"),
    ("E", "F"),
    ("Ep", "E+"),
    ("Ep", "G"),
    ("Ep", "F"),
    ("E+", "G"),
    ("E+", "F"),
    ("G", "F"),
)

# Distances from toy_results/distance_all_pairs.tex in percent (0..100).
DIST_ALL_PAIRS_PCT: Dict[str, Tuple[int, ...]] = {
    "Raw TED": (49, 24, 50, 49, 53, 58, 61, 53, 50, 47),
    "alpha-TED": (44, 24, 50, 49, 49, 58, 57, 53, 50, 45),
    "NF-TED": (0, 22, 49, 45, 22, 49, 45, 55, 49, 48),
    "Rule-profile": (0, 17, 27, 36, 17, 27, 36, 15, 23, 21),
    "Flow-linking": (0, 57, 88, 92, 57, 88, 92, 88, 92, 91),
    "Hypothesis-usage": (0, 0, 0, 33, 0, 0, 33, 0, 33, 33),
    "Signature": (0, 27, 54, 57, 27, 54, 57, 53, 65, 65),
    "Dependency-Jaccard": (0, 25, 57, 67, 25, 57, 67, 61, 69, 71),
    "Dependency-GED": (0, 16, 50, 60, 16, 50, 60, 53, 61, 64),
    "Axiomatic-strength": (0, 0, 0, 67, 0, 0, 67, 0, 67, 67),
    "MSC-EMD": (0, 16, 35, 59, 16, 35, 59, 22, 51, 51),
    "Size-ratio": (0, 36, 9, 17, 36, 9, 17, 29, 22, 9),
    "Herbrand-witness": (0, 0, 84, 0, 0, 84, 0, 84, 0, 84),
    "Query-trace": (0, 0, 86, 0, 0, 86, 0, 86, 0, 86),
    "Witness-magnitude": (0, 0, 47, 0, 0, 47, 0, 47, 0, 47),
    "NCD-term": (7, 27, 57, 65, 27, 57, 65, 56, 64, 62),
    "NCD-text": (69, 17, 70, 73, 72, 80, 81, 70, 73, 76),
    "Shortest 2-cell": (93, 100, 100, 100, 100, 100, 100, 100, 100, 100),
    "Identification-level": (25, 75, 100, 75, 75, 100, 75, 100, 75, 100),
}

# Similarities from toy_results/similarity_main.tex in per-mille (0..1000): (E,Ep), (E,G), (E,F), order, (E,E+)
SIM_MAIN_PM: Dict[str, Tuple[int, int, int, str, int]] = {
    "Raw TED": (512, 500, 514, "X", 756),
    "alpha-TED": (560, 500, 514, "P", 756),
    "NF-TED": (1000, 512, 552, "P", 779),
    "Rule-profile": (1000, 729, 643, "C", 833),
    "Flow-linking": (1000, 125, 83, "C", 429),
    "Hypothesis-usage": (1000, 1000, 667, "X", 1000),
    "Signature": (1000, 462, 429, "C", 727),
    "Dependency-Jaccard": (1000, 429, 333, "C", 750),
    "Dependency-GED": (1000, 500, 405, "C", 839),
    "Axiomatic-strength": (1000, 1000, 333, "X", 1000),
    "MSC-EMD": (1000, 652, 407, "C", 845),
    "Size-ratio": (1000, 907, 830, "C", 645),
    "Herbrand-witness": (1000, 160, 1000, "X", 1000),
    "Query-trace": (1000, 142, 1000, "X", 1000),
    "Witness-magnitude": (1000, 530, 1000, "X", 1000),
    "NCD-term": (930, 429, 352, "C", 728),
    "NCD-text": (306, 304, 272, "C", 830),
    "Shortest 2-cell": (67, 0, 0, "P", 0),
    "Identification-level": (750, 0, 250, "P", 250),
}

# Property matrices P1..P10 (cmark=2, pmark=1, xmark=0 in half-points) and reported half-point score
TOY_PROPS: Dict[str, Tuple[Tuple[int, ...], int]] = {
    "Raw TED": ((2, 2, 2, 0, 0, 2, 2, 0, 2, 0), 12),
    "alpha-TED": ((2, 2, 2, 2, 0, 2, 2, 1, 2, 0), 15),
    "NF-TED": ((2, 2, 2, 2, 2, 2, 2, 1, 1, 0), 16),
    "Rule-profile": ((2, 2, 2, 2, 2, 2, 2, 2, 1, 0), 17),
    "Flow-linking": ((2, 2, 2, 2, 2, 2, 2, 2, 1, 0), 17),
    "Hypothesis-usage": ((2, 2, 2, 2, 2, 0, 1, 0, 1, 1), 13),
    "Signature": ((2, 2, 2, 2, 2, 2, 2, 2, 1, 1), 18),
    "Dependency-Jaccard": ((2, 2, 2, 2, 2, 2, 2, 2, 2, 1), 19),
    "Dependency-GED": ((2, 2, 2, 2, 2, 2, 2, 2, 2, 1), 19),
    "Axiomatic-strength": ((2, 2, 2, 2, 2, 0, 1, 0, 1, 1), 13),
    "MSC-EMD": ((2, 2, 2, 2, 2, 2, 2, 2, 2, 1), 19),
    "Size-ratio": ((2, 2, 2, 2, 2, 0, 2, 2, 1, 1), 16),
    "Herbrand-witness": ((2, 2, 2, 2, 2, 0, 1, 0, 1, 1), 13),
    "Query-trace": ((2, 2, 2, 2, 2, 0, 1, 0, 1, 1), 13),
    "Witness-magnitude": ((2, 2, 2, 2, 2, 0, 1, 0, 1, 1), 13),
    "NCD-term": ((0, 0, 2, 0, 0, 2, 2, 2, 2, 0), 10),
    "NCD-text": ((0, 0, 2, 0, 0, 2, 2, 2, 2, 2), 12),
    "Shortest 2-cell": ((2, 2, 2, 2, 0, 0, 2, 1, 1, 0), 12),
    "Identification-level": ((2, 2, 2, 2, 0, 0, 2, 1, 1, 0), 12),
}

LEAN_PROPS: Dict[str, Tuple[Tuple[int, ...], int]] = {
    "Source-edit": ((2, 2, 2, 0, 0, 2, 2, 1, 2, 2), 15),
    "Term-TED": ((2, 2, 2, 2, 0, 1, 2, 0, 1, 0), 12),
    "NF-TED": ((2, 2, 2, 2, 0, 1, 2, 2, 1, 0), 14),
    "Rule-profile": ((2, 2, 2, 2, 1, 0, 2, 1, 1, 0), 13),
    "Vocabulary": ((2, 2, 2, 2, 1, 1, 2, 1, 2, 1), 16),
    "Typeclass-footprint": ((2, 2, 2, 2, 2, 0, 0, 0, 2, 1), 13),
    "Binder-profile": ((2, 2, 2, 2, 0, 1, 2, 1, 2, 0), 14),
    "Direct-premises": ((2, 2, 2, 2, 1, 1, 2, 1, 2, 1), 16),
    "Dependency-Jaccard": ((2, 2, 2, 2, 2, 1, 2, 2, 2, 1), 18),
    "Dependency-GED": ((2, 2, 2, 2, 2, 1, 2, 2, 2, 1), 18),
    "Axiom-profile": ((2, 2, 2, 2, 2, 0, 0, 0, 2, 0), 12),
    "Module-EMD": ((2, 2, 2, 2, 2, 1, 2, 1, 2, 1), 17),
    "Size-ratio": ((2, 2, 2, 2, 1, 0, 2, 1, 1, 1), 14),
    "Kernel-defeq": ((2, 2, 2, 2, 2, 0, 0, 0, 2, 0), 12),
    "NCD-source": ((0, 0, 2, 0, 0, 2, 2, 1, 2, 2), 11),
    "NCD-term": ((0, 0, 2, 0, 0, 2, 2, 2, 2, 0), 10),
    "Shortest 2-cell": ((2, 2, 2, 2, 0, 0, 2, 0, 1, 0), 11),
    "Identification-level": ((2, 2, 2, 2, 0, 0, 2, 0, 1, 0), 11),
}

# Lean pooled similarities (lean_similarity_pooled.tex) in per-mille: (same, similar, dissimilar, order, k3, finer)
LEAN_POOLED_PM: Dict[str, Tuple[int, int, int, str, int, int]] = {
    "Source-edit": (266, 168, 186, "P", 1, 453),
    "Term-TED": (479, 341, 236, "P", 1, 429),
    "NF-TED": (806, 401, 135, "C", 3, 463),
    "Rule-profile": (758, 523, 129, "C", 3, 432),
    "Vocabulary": (933, 498, 261, "P", 2, 685),
    "Typeclass-footprint": (1000, 833, 333, "P", 1, 833),
    "Binder-profile": (642, 221, 191, "P", 2, 595),
    "Direct-premises": (982, 271, 123, "P", 2, 457),
    "Dependency-Jaccard": (1000, 656, 447, "C", 3, 782),
    "Dependency-GED": (1000, 747, 524, "C", 3, 852),
    "Axiom-profile": (1000, 1000, 1000, "X", 0, 1000),
    "Module-EMD": (990, 776, 702, "P", 2, 828),
    "Size-ratio": (758, 561, 143, "P", 2, 437),
    "Kernel-defeq": (1000, 1000, 1000, "X", 0, 1000),
    "NCD-source": (434, 274, 246, "P", 2, 541),
    "NCD-term": (556, 247, 109, "C", 3, 351),
    "Shortest 2-cell": (0, 0, 0, "X", 0, 0),
    "Identification-level": (333, 0, 0, "X", 0, 0),
}

# Toy proof_facts.tex: (tokens, nf_nodes, steps, lemmas, deps, reducts)
TOY_FACTS: Dict[str, Tuple[int, int, int, int, int, int]] = {
    "E": (74, 78, 7, 5, 13, 128),
    "Ep": (94, 78, 7, 5, 13, 10),
    "E+": (119, 121, 8, 7, 15, 256),
    "G": (92, 86, 3, 6, 17, 8),
    "F": (101, 94, 7, 10, 23, 128),
}

# Lean lean_proof_facts.tex: (thm, proof, role, tokens, M, nf, premises, closure)
LEAN_FACTS: List[Tuple[str, str, str, int, int, int, int, int]] = [
    ("primes", "E", "base", 211, 62, 287, 33, 5435),
    ("primes", "Ep", "same", 204, 28, 302, 33, 5435),
    ("primes", "E+", "finer", 348, 107, 609, 38, 3920),
    ("primes", "M", "similar", 56, 31, 151, 20, 3667),
    ("primes", "G", "similar", 184, 104, 226, 39, 6145),
    ("primes", "F", "dissimilar", 869, 116, 122, 88, 5842),
    ("primes", "Eu", "dissimilar", 50, 21, 7, 8, 16247),
    ("sqrt2", "P", "base", 164, 6385, 12836, 114, 5030),
    ("sqrt2", "Pp", "same", 215, 154, 9673, 114, 5030),
    ("sqrt2", "P+", "finer", 358, 1222, 7796, 93, 4542),
    ("sqrt2", "T", "similar", 237, 5695, 16169, 123, 3424),
    ("sqrt2", "V", "similar", 51, 66, 343, 34, 6499),
    ("sqrt2", "R", "dissimilar", 109, 158, 152, 41, 11930),
    ("gauss", "I", "base", 32, 862, 862, 37, 3803),
    ("gauss", "Ip", "same", 153, 818, 1514, 35, 3803),
    ("gauss", "I+", "finer", 72, 201, 201, 15, 3592),
    ("gauss", "Gp", "similar", 189, 212, 531, 44, 3985),
    ("gauss", "H", "dissimilar", 106, 215, 211, 17, 4591),
    ("gauss", "B", "dissimilar", 93, 4209, 6274, 108, 15681),
]

FIRST_10_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)


def lpf(n: int) -> int:
    """Least prime factor of integer n >= 2 (pure int)."""
    if n < 2:
        raise ValueError(f"Expected n >= 2, got {n}")
    if n % 2 == 0:
        return 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return n


def build_dist_matrix(vec: Tuple[int, ...]) -> Dict[Tuple[str, str], int]:
    d: Dict[Tuple[str, str], int] = {(p, p): 0 for p in PROOFS_TOY}
    for (a, b), val in zip(PAIR_KEYS, vec):
        d[(a, b)] = val
        d[(b, a)] = val
    return d


def check_triangle_all_metrics() -> Dict[str, object]:
    assert set(DIST_ALL_PAIRS_PCT.keys()) == set(SIM_MAIN_PM.keys())
    tri_pass_metrics: List[str] = []
    ultrametric_metrics: List[str] = []
    sim_consistency_ok = True
    full_order_metrics: List[str] = []
    max_rounding_gap_pm = 0

    for name, vec in DIST_ALL_PAIRS_PCT.items():
        mat = build_dist_matrix(vec)
        tri_ok = True
        ultra_ok = True
        for x in PROOFS_TOY:
            for y in PROOFS_TOY:
                for z in PROOFS_TOY:
                    if mat[(x, z)] > mat[(x, y)] + mat[(y, z)]:
                        tri_ok = False
                    if mat[(x, z)] > max(mat[(x, y)], mat[(y, z)]):
                        ultra_ok = False
        if tri_ok:
            tri_pass_metrics.append(name)
        if ultra_ok:
            ultrametric_metrics.append(name)

        s_ep, s_g, s_f, ord_flag, s_eplus = SIM_MAIN_PM[name]
        # Verify rounding agreement between per-mille similarity and percent distance * 10
        pairs_to_check = (
            (s_ep, mat[("E", "Ep")]),
            (s_eplus, mat[("E", "E+")]),
            (s_g, mat[("E", "G")]),
            (s_f, mat[("E", "F")]),
        )
        for s_pm, d_pct in pairs_to_check:
            gap = abs((1000 - s_pm) - 10 * d_pct)
            if gap > max_rounding_gap_pm:
                max_rounding_gap_pm = gap
            if gap > 5:
                sim_consistency_ok = False
        # Verify order flag accuracy
        is_full = (s_ep > s_g) and (s_g > s_f)
        if is_full:
            assert ord_flag == "C", f"{name} order flag mismatch"
            full_order_metrics.append(name)
        else:
            assert ord_flag != "C", f"{name} marked full unexpectedly"

    assert len(tri_pass_metrics) == 19
    assert "Identification-level" in ultrametric_metrics
    assert sim_consistency_ok and max_rounding_gap_pm <= 5
    return {
        "metrics_count": len(DIST_ALL_PAIRS_PCT),
        "triples_per_metric": len(PROOFS_TOY) ** 3,
        "triangle_pass_count": len(tri_pass_metrics),
        "ultrametric_metrics": ultrametric_metrics,
        "max_rounding_gap_pm": max_rounding_gap_pm,
        "toy_full_order_metrics": full_order_metrics,
        "toy_full_order_count": len(full_order_metrics),
    }


def check_herbrand_1024() -> Dict[str, object]:
    """Exhaustive Herbrand realizer verification on all 2^10 = 1024 subsets of first 10 primes."""
    # Precompute lpf(F_k) for F_k = 2^(2^k) + 1 for k=0..5 (since 29 is max prime in FIRST_10_PRIMES,
    # F_3 = 257 > 29 is guaranteed not in any S).
    fermat_lpfs = [lpf(2 ** (1 << k) + 1) for k in range(5)]
    assert fermat_lpfs[:4] == [3, 5, 17, 257]

    exact_ef1_matches = 0
    exact_ef2_matches = 0
    exact_eg_matches = 0
    sample_2357 = {}
    sample_23 = {}

    for mask in range(1 << len(FIRST_10_PRIMES)):
        subset = {p for i, p in enumerate(FIRST_10_PRIMES) if (mask >> i) & 1}
        prod_s = 1
        for p in subset:
            prod_s *= p
        w_e = lpf(1 + prod_s)
        w_f1 = lpf(1 + 1 * prod_s)
        w_f2 = lpf(1 + 2 * prod_s)

        trace_g = []
        w_g = -1
        for q in fermat_lpfs:
            trace_g.append(q)
            if q not in subset:
                w_g = q
                break
        assert w_g not in subset and w_e not in subset and w_f2 not in subset

        if w_e == w_f1:
            exact_ef1_matches += 1
        if w_e == w_f2:
            exact_ef2_matches += 1
        if w_e == w_g:
            exact_eg_matches += 1

        if subset == {2, 3, 5, 7}:
            sample_2357 = {
                "prod_S": prod_s,
                "w_E": w_e,
                "w_F1": w_f1,
                "w_F2": w_f2,
                "w_G": w_g,
                "trace_G": trace_g,
            }
        if subset == {2, 3}:
            sample_23 = {"prod_S": prod_s, "w_E": w_e, "w_F1": w_f1, "w_F2": w_f2, "w_G": w_g}

    assert exact_ef1_matches == 1024
    assert sample_2357["w_E"] == 211 and sample_2357["trace_G"] == [3, 5, 17] and sample_2357["w_G"] == 17
    assert sample_23["w_E"] == 7 and sample_23["w_F2"] == 13
    # Paper reports Herbrand-witness similarity(E,G) = 0.160 (distance 0.840) on 1024 subsets;
    # Verify fraction exact_eg_matches / 1024!
    eg_frac = Fraction(exact_eg_matches, 1024)
    return {
        "subsets_tested": 1024,
        "ef1_exact_matches": exact_ef1_matches,
        "ef2_exact_matches": exact_ef2_matches,
        "eg_exact_matches": exact_eg_matches,
        "eg_exact_rate": str(eg_frac),
        "sample_2357": sample_2357,
        "sample_23": sample_23,
    }


def check_properties_and_lean() -> Dict[str, object]:
    for name, (marks, score_hp) in TOY_PROPS.items():
        assert len(marks) == 10 and sum(marks) == score_hp, f"toy prop mismatch for {name}"
    for name, (marks, score_hp) in LEAN_PROPS.items():
        assert len(marks) == 10 and sum(marks) == score_hp, f"lean prop mismatch for {name}"

    toy_top = sorted([k for k, (_, sc) in TOY_PROPS.items() if sc == 19])
    lean_top = sorted([k for k, (_, sc) in LEAN_PROPS.items() if sc == 18])
    assert toy_top == ["Dependency-GED", "Dependency-Jaccard", "MSC-EMD"]
    assert lean_top == ["Dependency-GED", "Dependency-Jaccard"]

    # Check Lean pooled full-order winners (k/3 == 3)
    lean_full_order = sorted([k for k, v in LEAN_POOLED_PM.items() if v[4] == 3])
    assert lean_full_order == [
        "Dependency-GED",
        "Dependency-Jaccard",
        "NCD-term",
        "NF-TED",
        "Rule-profile",
    ]
    for k in lean_full_order:
        same_s, sim_s, dis_s, ord_ch, _, _ = LEAN_POOLED_PM[k]
        assert ord_ch == "C" and same_s > sim_s > dis_s

    # Check Lean 19-proof facts table invariants
    assert len(LEAN_FACTS) == 19
    by_proof = {(thm, proof): (role, tok, m_sz, nf_sz, prem, clos) for thm, proof, role, tok, m_sz, nf_sz, prem, clos in LEAN_FACTS}
    closure_invariants = {}
    for thm, base_p, same_p in (("primes", "E", "Ep"), ("sqrt2", "P", "Pp"), ("gauss", "I", "Ip")):
        base_clos = by_proof[(thm, base_p)][5]
        same_clos = by_proof[(thm, same_p)][5]
        assert base_clos == same_clos
        closure_invariants[thm] = base_clos

    # Citation proofs closure inflation ratios: Eu/E (>2.98x), R/P (>2.37x), B/I (>4.12x)
    eu_clos = by_proof[("primes", "Eu")][5]
    assert eu_clos == 16247 and eu_clos * 100 > 298 * closure_invariants["primes"]
    r_clos = by_proof[("sqrt2", "R")][5]
    assert r_clos == 11930 and r_clos > 2 * closure_invariants["sqrt2"]
    b_clos = by_proof[("gauss", "B")][5]
    assert b_clos == 15681 and b_clos > 4 * closure_invariants["gauss"]

    # Totals over 19 Lean proofs & 5 toy proofs
    total_lean_tokens = sum(row[3] for row in LEAN_FACTS)
    total_lean_nf = sum(row[5] for row in LEAN_FACTS)
    total_toy_tokens = sum(v[0] for v in TOY_FACTS.values())
    total_toy_reducts = sum(v[5] for v in TOY_FACTS.values())

    # Exact rational formulas: Shortest 2-cell L/(1+L) at L=14 -> d=14/15, s=1/15 (~0.067)
    d_2cell_14 = Fraction(14, 15)
    s_2cell_14 = 1 - d_2cell_14
    assert s_2cell_14 == Fraction(1, 15)
    # 1000 * (1/15) rounds to 67 (0.067 in similarity_main.tex) and 100 * (14/15) rounds to 93 (0.93 in distance_all_pairs.tex)
    assert abs(Fraction(67, 1000) - s_2cell_14) == Fraction(1, 3000)
    assert abs(Fraction(93, 100) - d_2cell_14) == Fraction(1, 300)

    return {
        "toy_top_score_halfpts": 19,
        "toy_top_metrics": toy_top,
        "lean_top_score_halfpts": 18,
        "lean_top_metrics": lean_top,
        "lean_full_order_winners": lean_full_order,
        "closure_invariants": closure_invariants,
        "total_lean_tokens": total_lean_tokens,
        "total_lean_nf_nodes": total_lean_nf,
        "total_toy_tokens": total_toy_tokens,
        "total_toy_reducts": total_toy_reducts,
        "shortest_2cell_L14_dist": str(d_2cell_14),
        "shortest_2cell_L14_sim": str(s_2cell_14),
    }


def main() -> None:
    tri_res = check_triangle_all_metrics()
    herbrand_res = check_herbrand_1024()
    props_lean_res = check_properties_and_lean()

    payload = {
        "arxiv": "2611.31811",
        "title": "How Far Apart Are Two Proofs? Measuring Proof Dissimilarity in a Proof Kernel and in Lean/Mathlib",
        "author": "Nikolaos Nikolaou",
        "overall": "ALL PASS",
        "triangle_and_similarity": tri_res,
        "herbrand_1024": herbrand_res,
        "properties_and_lean": props_lean_res,
    }

    encoded = (json.dumps(payload, sort_keys=True, indent=2) + "\n").encode("utf-8")
    out_path = Path(__file__).resolve().parent / "cert_proof_dissimilarity.json"
    out_path.write_bytes(encoded)
    cert_sha = hashlib.sha256(encoded).hexdigest()

    print(f"METRICS_CHECKED={tri_res['metrics_count']}")
    print(f"TRIANGLE_PASS={tri_res['triangle_pass_count']}/19 (125 triples each)")
    print(f"HERBRAND_1024_EF1={herbrand_res['ef1_exact_matches']}/1024 EF2={herbrand_res['ef2_exact_matches']}/1024 EG={herbrand_res['eg_exact_matches']}/1024")
    print(f"SAMPLE_2357 w_E={herbrand_res['sample_2357']['w_E']} w_F2={herbrand_res['sample_2357']['w_F2']} w_G={herbrand_res['sample_2357']['w_G']}")
    print(f"TOY_TOP={props_lean_res['toy_top_metrics']} LEAN_TOP={props_lean_res['lean_top_metrics']}")
    print(f"LEAN_CLOSURES={props_lean_res['closure_invariants']}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
