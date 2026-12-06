# `c`-Structures and Trace Methods Beyond Connective Rings

- **arXiv:** [2509.14774](https://arxiv.org/abs/2509.14774)
- **Authors:** Ishan Levy, Vladimir Sosnilo
- **Domain:** Algebraic K-Theory, Stable Infinity-Categories & Algebraic Stacks
- **Theorem Target (`#1046`):** Theorems `thm:nilpintro` (`thm:truncating_invariants`), `thm:catresintro` (`cor:resolution_full`), and Stack DGM Generalization (*c-structures and trace methods beyond connective rings*)

## Core Results Captured

1. **Resolution of `c`-Categories by Connective Ring Spectra (Theorem `thm:catresintro`):**
   Introduces `c`-structures (weak connectivity structures) of finite width `n` on stable `\infty`-categories `C`, generalizing Bondarko bounded weighted categories (width `0`) and `-1`-connective rings. Every `\kappa`-small `c`-category `C` of width `n >= 1` admits a canonical exact complex `0 -> C -> C_0 -> C_1 -> ... -> C_n -> 0` where each `C_i \simeq Perf(R_i)` for a connective ring spectrum `R_i` and every localizing invariant vanishes on `C_0, ..., C_{n-1}`, giving `E(C) \cong \Sigma^{-n} E(C_n)`.
2. **Dundas-Goodwillie-McCarthy for Nilpotent Extensions of `c`-Categories (Theorem `thm:nilpintro`):**
   Whenever `f: C -> D` is a morphism of `c`-categories inducing a nilpotent extension on bounded ind-objects `Ind(C)^b -> Ind(D)^b`, `f` induces an equivalence `E(C) \xrightarrow{\sim} E(D)` on every truncating localizing invariant `E` (in particular `K^{inv} = fib(K \to TC)`), giving pullback squares `K((Z/p^n)^{hG}) -> K(F_p^{hG})` vs `TC` for finite cohomological dimension pro-`p` groups `G`.
3. **Trace Methods on Quasi-Geometric Stacks & Weak Approximability (Sections `sec:stacks`):**
   Proves `Perf(X)` inherits a natural `c`-structure for broad classes of quasi-geometric algebraic stacks `X` (with affine nilpotent thickenings giving nilpotent extensions of `c`-categories), extending Dundas-Goodwillie-McCarthy trace methods directly to stacks and resolving the Canonaco-Neeman-Stellari axiom necessity question for weak approximability.

## Verification Artifacts

- `verify_levy_sosnilo_c_structures_trace.py`: Zero-float stdlib Python check verifying (1) exact categorical resolution `E(C) \cong \Sigma^{-n} E(C_n)` shift/Euler alternation `(-1)^n` over chains of localizing sequences `0 -> C -> C_0 -> ... -> C_n -> 0` with `E(C_i) = 0` for `i < n`, (2) width-reduction recursion on `Ind(C)^{b,\kappa} / C` chains, and (3) Mayer-Vietoris / DGM pullback rank preservation for pro-`p` group cohomology models.
- `LevySosniloCStructuresTrace.lean`: Lean 4.36.0 formalization of 20 `c`-category resolution width, suspension shift `n`, and nilpotent ideal exponent identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
