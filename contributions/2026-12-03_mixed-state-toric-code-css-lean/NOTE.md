# Mixed-State & Gapless Topological Phases: Constructive Lean 4 Universal Toric-Code Logical Qubits k = 2 & 3-Level Mixed-State Purity Bound + Zero-Axiom [] Exhaustive 81-Pair L=3 CSS Commutativity Kernel

- **Original Paper:** Rui Wen, Alison Warman, Francisco Divi, Dominic V. Else, Sakura Schafer-Nameki, [arXiv:2612.02573](https://arxiv.org/abs/2612.02573)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e6857277a98b0012`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mixed_state_toric_code_css.py`](src/verify_mixed_state_toric_code_css.py), [`lean/MixedStateToricCodeCSS.lean`](lean/MixedStateToricCodeCSS.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Wen, Alison Warman, Francisco Divi, Dominic V. Else, and Sakura Schafer-Nameki ([arXiv:2612.02573](https://arxiv.org/abs/2612.02573), *Mixed-State and Gapless Topological Phases: a Unified Framework*) unify mixed-state and gapless topological phases via symmetry topological field theory and CSS/stabilizer diagnostics.

## Our Verified Contribution

1. **Universal Toric-Code Logical Qubits `k = 2*L^2 - 2*(L^2 - 1) = 2` (for all `L >= 2`), Universal 3-Level Mixed-State Purity Lower Bound `Tr(rho^2) >= 1/3` & Zero-Axiom `[]` Exhaustive 81-Pair `L = 3` Toric-Code CSS Stabilizer Commutativity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact topological degeneracy and all `9 x 9 = 81` vertex-plaquette overlaps `|A_v cap B_p| mod 2 = 0`.
2. **`L = 3, 4` Toric-Code CSS Commutativity, Exact Logical Dimension `k = 2` & Depolarized Mixed-State Purity Audit (Python `0/0/0`):** certifies exact GF(2) CSS orthogonality and purity bounds.
