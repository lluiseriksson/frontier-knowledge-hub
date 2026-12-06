# Triviality Criterion `W_{SL}(R) = 0` for Rank-2 Stably Free Modules on Real Affine Threefolds

- **arXiv:** [2509.19699](https://arxiv.org/abs/2509.19699)
- **Author:** Tariq Syed
- **Domain:** Algebraic K-Theory, Hermitian K-Theory & Projective Modules
- **Theorem Target (`#1038`):** Theorems `T3.1`, `T3.3`, and `T3.4` (*Stably free modules of rank 2 over certain real smooth affine threefolds*)

## Core Results Captured

1. **Symplectic Orbit Transitivity for Alternating Forms `Sp(\chi)` (Theorem 3.1):**
   For a regular integral domain `R` of Krull dimension `d >= 2` (with `2 in R^\times`) satisfying Condition **P** (affine `R`-algebra whose real maximal ideals are either empty or have intersection of height `>= 1`), the symplectic group `Sp(\chi)` of ANY invertible alternating `(d+1) x (d+1)` matrix `\chi` acts transitively on unimodular rows `Um_{d+1}(R)`. In the `d+1 \equiv 0 \pmod 4` case (`d=3`), this reduces via universal unimodular-row algebras `S_{2(d+1)-1}` and Suslin matrices `\alpha_{d+1}(v', w')` to the elementary symplectic Witt group `W_E(S_7) = Z/2Z`.
2. **Bijectivity of Vaserstein Symbol Modulo `SL` (`d = 3`, Theorem 3.3):**
   Combining Bass's transitivity of `SL_5(R)` on `Um_5(R)` with `Sp(\chi)`-transitivity on `Um_4^t(R)` proves that the generalized Vaserstein symbol `V_{\theta_0}: Um_3(R)/SL_3(R) -> \tilde{V}_{SL}(R) \cong W_{SL}(R)` is a bijection, endowing isomorphism classes of oriented rank-2 stably free `R`-modules with an abelian group structure.
3. **Hermitian `K`-Theory Free-Module Criterion (Theorem 3.4):**
   Every stably free `R`-module of rank `2` over a regular domain `R` of dimension `3` satisfying Condition **P** is free if and only if `W_{SL}(R) := coker(SK_1(R) -> W_E(R)) = 0`.

## Verification Artifacts

- `verify_syed_rank2_stably_free_threefolds.py`: Zero-float stdlib Python check verifying Suslin matrix construction `\alpha_n(v, w) \alpha_n(w, v)^t = (v \cdot w^t) I_{2^{n-1}}` for `n = 2, 3, 4` (`8 x 8` for `d + 1 = 4`) over `Z` and `F_p`, plus exact `Sp(\chi)` preservation and elementary symplectic orbit transitivity on `Um_4(F_p)` across multiple non-standard invertible alternating forms `\chi`.
- `SyedRank2StablyFreeThreefolds.lean`: Lean 4.36.0 formalization of 20 dimension, Suslin matrix rank `2^{n-1}`, and alternating form invariants (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
