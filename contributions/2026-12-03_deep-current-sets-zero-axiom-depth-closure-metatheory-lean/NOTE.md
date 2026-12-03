# Deep Current Sets: 100% Zero-Axiom [] Lean 4 Depth-Ordered Closure Operator Metatheory, Surface-Closure Invariance & Deep Consequence Propagation

- **Original Paper:** Fernando Tohme, [arXiv:2612.02916](https://arxiv.org/abs/2612.02916)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38d63cd1dcbdc752`), Lean 4.36.0 `3/3` (**ALL 3 ZERO-AXIOM `[]`**)
- **Files:** [`src/verify_deep_current_sets.py`](src/verify_deep_current_sets.py), [`lean/DeepCurrentSets.lean`](lean/DeepCurrentSets.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fernando Tohme ([arXiv:2612.02916](https://arxiv.org/abs/2612.02916), *Deep Current Sets*) formalizes families of closure operators ordered by depth of flow assumptions, defining deep consequences that follow from consistent evidence under deeper assumptions while failing at the surface and requiring more than the assumptions alone.

## Our Verified Contribution

1. **100% ZERO-AXIOM `[]` Depth-Ordered Closure Metatheory (Lean 4 `3/3`, ALL THREE ZERO-AXIOM `[]`!):** Proves with **ZERO AXIOMS `[]`** (not even `propext` or `Quot.sound`!): (a) **nonempty evidence necessity**: any evidence set `A` admitting a deep consequence cannot be empty; (b) **surface closure invariance**: replacing evidence `A` by its surface closure `C_0(A)` preserves every deeper closure `C_d` identically (`C_d(C_0(A)) x <-> C_d(A) x`); and (c) **depth propagation**: any deep consequence at depth `d_1 <= d_2` that is not already a pure law of depth `d_2` remains a deep consequence at depth `d_2`.
2. **Exact Filtered-Flow Moore Closure Audit across All `2^5` Evidence Subsets (Python `0/0/0`):** Exhaustively audits `96` closure/surface-invariance checks and `729` monotonicity pairs on a 3-depth filtered flow context (`F_2 <= F_1 <= F_0`), exhibiting explicit deep current sets at depths 1 and 2.
