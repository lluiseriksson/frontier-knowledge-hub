# Sweep #424 — Nearly Optimal Negation Bounds for Monotone Boolean Functions (Resolving Jukna 2004): Complete Constructive Lean 4 Proofs of lem:amplification & lem:generalized-amplification (`arXiv:2612.00464`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Gulce Kardes ([arXiv:2612.00464](https://arxiv.org/abs/2612.00464))
- **Contribution:** `contributions/2026-12-02_monotone-boolean-negation-bounds-complete-amplification-lemmas-lean` (#407)
- **Verification:** Python `0/0/0` (`dca536e27c5d0291`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves `b_j + 1 = 2^{j+1}`, zero-axiom `Maj_3` restriction & monotonicity identities, the FULL inductive proof of `lem:amplification` (`L_{<=j}(T_j) >= L_{<=0}(h)` for ALL `j in N`), and the FULL proof of `lem:generalized-amplification` (`L_{<=j+1}(U_{j+1}) >= min(L_{<=0}(h), L_{<=0}(H))`)!
  - **Exhaustive First-NOT Elimination Audit:** simulates concrete first-NOT-gate collapsing on `93/93` disagreeing monotone functions (out of `98`) for both `T_1` and `U_1`, plus `b_j = 2^{j+1} - 1` across `j = 0..30`.
