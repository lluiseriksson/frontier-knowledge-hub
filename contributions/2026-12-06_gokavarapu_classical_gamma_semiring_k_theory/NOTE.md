# Projective Modules and Classical Algebraic $K$-Theory of Non-Commutative $\Gamma$-Semirings (Gokavarapu, `arXiv:2512.11097`)

- **Cycle:** `962`
- **Date:** `2026-12-06`
- **Paper:** *Projective Modules and Classical Algebraic $K$-Theory of Non-Commutative $\Gamma$-Semirings* (`main.tex`)
- **Author:** Chandrasekhar Gokavarapu
- **ArXiv:** `2512.11097` (`math.RA`, `math.KT`)
- **Primary Lemma:** `gokavarapu_classical_gamma_semiring_k_theory`
- **Verification:** `OVH Python (verify_gokavarapu_classical_gamma_semiring_k_theory.py, -W error) + Lean 4.36.0 (GokavarapuClassicalGammaSemiringKTheory.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Results
1. **Exact Category $\mathrm{Proj}_\Gamma(T)$ (`Proposition prop:exact`):**
   Over a non-commutative $n$-ary $\Gamma$-semiring $(T, +, \Gamma, \tilde{\mu})$ ($\tilde{\mu} \colon T^n \times \Gamma^{n-1} \to T$, additive and zero-absorbing in every $T$-slot and $n$-ary associative), finitely generated projective bi-$\Gamma$-modules with split short exact sequences form a Quillen exact category and Waldhausen category $(\mathrm{Proj}_\Gamma(T), \mathsf{cof}, \mathsf{weq})$.
2. **Grothendieck Group $K_0^\Gamma(T)$ & Whitehead Group $K_1^\Gamma(T)$:**
   Defines $K_0^\Gamma(T)$ from stable isomorphism classes in $\mathrm{Proj}_\Gamma(T)$ and $K_1^\Gamma(T) \cong \mathrm{GL}(T)/E(T)$ via $\Gamma$-weighted elementary matrices and non-commutative Steinberg relations, proving the $\Gamma$-semiring Whitehead Lemma and exact sequences connecting $K_0^\Gamma$ and $K_1^\Gamma$.
3. **Foundational Bridge to $K_\Gamma(T) = \Omega |S_\bullet \mathrm{Proj}_\Gamma(T)|$:**
   Provides the classical $K_0, K_1$ foundation underlying higher Waldhausen/Quillen spectra for non-commutative $n$-ary $\Gamma$-semirings.
