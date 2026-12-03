# Partial Sounding for Pattern-Reconfigurable MIMO: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Unsounded-Mode Expansion Rate Dominance, Strict-Gain Criterion & Sounding-Schedule Subset Transitivity

- **Original Paper:** Shaoyang Sun, Chongwen Huang, [arXiv:2612.01634](https://arxiv.org/abs/2612.01634)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fed0bd805a77a27e`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_reconfig_mimo_modes.py`](src/verify_reconfig_mimo_modes.py), [`lean/ReconfigMimoModes.lean`](lean/ReconfigMimoModes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shaoyang Sun and Chongwen Huang ([arXiv:2612.01634](https://arxiv.org/abs/2612.01634), *Partial Sounding for Joint Mode and Beam Selection in Pattern-Reconfigurable MIMO*) show admitting unsounded radiation modes to the beam search strictly lifts achievable rate while holding the pilot packet fixed.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Mode-Expansion Rate Dominance (`Sounded ⊆ AllModes -> rate bSnd <= rate bAll`), Unsounded-Mode Strict-Gain Criterion & Sounding-Schedule Subset Transitivity (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves expanding beam search never loses peak rate with zero axioms.
2. **Exact-Q 6-Mode Pattern-Reconfigurable MIMO Audit (Python `0/0/0`):** certifies `best_sounded = 3 < 17/4 = best_all`.
