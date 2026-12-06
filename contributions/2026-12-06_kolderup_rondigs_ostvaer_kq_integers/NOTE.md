# Hermitian `K`-Theory and Milnor-Witt Motivic Cohomology over `Z`

- **arXiv:** [2509.16404](https://arxiv.org/abs/2509.16404)
- **Authors:** Hakon Kolderup, Oliver Rondigs, Paul Arne Ostvaer
- **Domain:** Algebraic & Hermitian K-Theory, Motivic Homotopy Theory & Arithmetic Geometry
- **Theorem Target (`#1043`):** Theorems `thm:coeff-KQZ`, `thm:coeff-KW`, and Bernoulli Table (`2509.16404`)

## Core Results Captured

1. **Very Effective Slice Spectral Sequence for `\KQ` over Arithmetic Schemes:**
   Extends Bachmann's identification of the very effective slices `\tilde{s}_*(\KQ)` with integral Milnor-Witt motivic cohomology `\tilde{M}\Z` from fields (`char != 2`) to schemes essentially smooth over a Dedekind scheme, proving strong convergence and rational collapse (Grothendieck-Riemann-Roch for rational hermitian `K`-groups) plus motivic Steenrod differential formulas.
2. **Explicit Bigraded Hermitian `K`-Groups `\pi_{s+(w)} \KQ_\Z` (Theorem `thm:coeff-KQZ`):**
   Determines `\pi_{s+(w)} \KQ_\Z` for all `(s, w)` via `(8, 4)`-Bott periodicity across the four weights `w mod 4`, expressing columns in terms of motivic cohomology groups `H^{1, 4m}`, `H^{2, 4m+1}`, `A_s = \ker(H^{2,s} \to \Z/2)`, algebraic `K`-groups `K_n(\Z)`, and Bernoulli denominators `w_{4k+2}`, `w_{4k+4}` (noting `\pi_{7,3} \KQ(\Z) \cong \Z` as the unique low-dimensional exception, and showing integral Bott periodicity conditional on Kummer-Vandiver).
3. **Complete Presentation of Higher Witt Ring `\pi_{\star} \KW_\Z` (Theorem `thm:coeff-KW`):**
   Inverting the motivic Hopf map `\eta` yields `\pi_{*+(*)} \KW_\Z \cong \Z[\alpha^{\pm 1}, \eta^{\pm 1}, \xi]/(2\xi, \xi^2)` (`|\alpha| = 4+(4)`, `|\xi| = 1+(0)`), recovering the periodic Witt group pattern `(\Z, \Z/2, 0, 0)` modulo `4` via `E_2`-collapse over `\Z`.

## Verification Artifacts

- `verify_kolderup_rondigs_ostvaer_kq_integers.py`: Zero-float stdlib Python check computing exact Bernoulli numbers `B_{2m}` (`m = 1..8`) and Von Staudt-Clausen denominators `w_{2m} = denom(B_{2m}/(4m))` via exact `Fraction`, verifying `(8, 4)`-periodicity across all `w mod 4` tables of `thm:coeff-KQZ` and the quadratic ideal relations `(2\xi, \xi^2)` in `\pi_{\star}\KW_\Z`.
- `KolderupRondigsOstvaerKqIntegers.lean`: Lean 4.36.0 formalization of 20 `(8, 4)`-Bott periodicity, mod-4 Witt grading, and arithmetic slice filtration bounds (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
