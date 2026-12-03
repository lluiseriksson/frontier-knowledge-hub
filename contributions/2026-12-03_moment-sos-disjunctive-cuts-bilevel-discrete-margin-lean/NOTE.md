# Moment-SOS Disjunctive Cuts for Integer Polynomial Bilevel Optimization: Constructive Lean 4 Discrete-Margin Equivalence, 2-Branch SOS Cut Soundness & Hull Preservation

- **Original Paper:** Victor Blanco, Diego Laborda-Gutierrez & Justo Puerto, [arXiv:2612.03483](https://arxiv.org/abs/2612.03483)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`34657c5ccc112edf`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_moment_sos_bilevel_cuts.py`](src/verify_moment_sos_bilevel_cuts.py), [`lean/MomentSOSBilevelCuts.lean`](lean/MomentSOSBilevelCuts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Victor Blanco, Diego Laborda-Gutierrez, and Justo Puerto ([arXiv:2612.03483](https://arxiv.org/abs/2612.03483), *On moment-SOS disjunctive cuts for integer polynomial bilevel optimization*) exploit the discrete margin of integer-valued follower polynomials to construct open bilevel-free regions whose semialgebraic disjunctive complements are outer-approximated via a single nested moment-SOS cut-generating SDP hierarchy.

## Our Verified Contribution

1. **Integer Discrete-Margin Equivalence, 2-Branch Putinar/SOS Cut Soundness & Disjunctive-Hull Preservation (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact integer discrete-margin equivalence `fImp < fCur <-> fImp + 1 <= fCur` and exclusion of integers from `(fCur - 1, fCur)`; (b) universal SOS non-negativity `0 <= sum q_k^2` AND exact 2-branch Putinar/SOS disjunctive cut `z^2 - 2z >= 0` on `{z <= 0} U {z >= 2}` strictly cutting off `z = 1` (`-1 < 0`); and (c) convex-hull cut preservation `a*c1 + b*c2 >= (a + b)*d` (`a, b >= 0`).
2. **527-Case Discrete-Margin, SOS Branch & Disjunctive-Hull Audit (Python `0/0/0`):** Audits `441` integer margin pairs, `41` two-branch SOS cut evaluations, and `45` convex-hull combinations.
