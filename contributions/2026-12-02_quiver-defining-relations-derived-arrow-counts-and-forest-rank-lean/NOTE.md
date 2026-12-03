# Quiver Defining Relations & Derived Arrow Counts: Constructive Spanning-Forest Full-Rank Proof, Derived Difference in Lean 4 & Exact Q-RREF Matrix Audit

- **Original Paper:** Bohan Xing, [arXiv:2612.01520](https://arxiv.org/abs/2612.01520)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32487c54febc1a3b`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_quiver_derived_arrow_counts.py`](src/verify_quiver_derived_arrow_counts.py), [`lean/QuiverDerivedArrowCounts.lean`](lean/QuiverDerivedArrowCounts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bohan Xing ([arXiv:2612.01520](https://arxiv.org/abs/2612.01520), *How defining relations control arrow counts under derived equivalence*) defines the relation graph `Gamma_C` and path-difference matrix `Delta_C` from the RREF of the relation coefficient matrix `C`, proves `|Q_1^A| - |Q_1^B| = delta(A) - delta(B)` (`eq:derived-difference`), Theorem `thm:arrow-count` (`delta(A) <= rank_Q Delta_C <= rk(Gamma_C)` with equality for arrow-disjoint paths), Corollary `cor:derived-arrow-count`, and Theorem `thm:skew-arrow-count` (`rank_Q Delta_C = |S| + |E|` for skew-gentle algebras).

## Our Verified Contribution

1. **Derived Difference & Constructive Leaf-Peeling Full-Rank Theorem (Lean 4):** Proves `eq:derived-difference` and `cor:derived-arrow-count`, proves constructively by leaf-peeling induction that the edge-difference matrix of ANY peeling-ordered forest on arrow-disjoint paths has full row rank (all linear-dependence coefficients vanish identically — core of the equality case of `thm:arrow-count`), proves the skew-gentle monomiality iff (`|S| + |E| = 0 <-> |S| = 0 ∧ |E| = 0`), and gives a zero-axiom cert of `Example eg:three-arms`.
2. **Exact `Fraction` RREF, `Gamma_C` & `Delta_C` Audit (Python `0/0/0`):** Reproduces `Example eg:three-arms` (`rk = 2`), verifies `rank_Q(Delta_C) = rk(Gamma_C)` across `12` arrow-disjoint presentations, verifies strict inequality `0 = rank_Q(Delta_C) < rk(Gamma_C)` across `6` overlapping-arrow families, and audits `16` skew-gentle `(|S|, |E|)` grids confirming `rank_Q(Delta_C) = |S| + |E|`.
