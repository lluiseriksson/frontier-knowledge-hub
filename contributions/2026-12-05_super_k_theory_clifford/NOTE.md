# Super `K`-Theory and Group Completion (arXiv:2609.02407)

- **Authors:** David Aretz, Luuk Stehouwer
- **Core Results:**
  - **Spectrum-Level Graded `K`-Theory via Group Completion (`Theorem B`):** Constructs connective `k^{ABS}_A = cofib(k^{C_2}_{A \hat\otimes Cl_{-1}} -> k^{C_2}_A)` and periodic `K^{gr}_A = k^{ABS}_A[beta^{-1}]` for real super Banach algebras strictly via $(\infty, 1)$-categorical group completion of projective graded modules, without Fredholm operators or Kasparov cycles, refined to lax symmetric monoidal functors on the Morita category `Bim(sBan)_infinity` via Smith ideals.
  - **Clifford Bott Periodicity & `\pi_0`-Obstruction Explained (`eq:ABSpectra`, `eq:Bottper`):** Proves `pi_i(t: k^{ABS}_{A \hat\otimes Cl_{-n}} -> Omega^n k^{ABS}_A)` is an isomorphism for all `i > 0` (so ABS failure is purely a `pi_0` phenomenon), and `K^{gr}_{A \hat\otimes Cl_{p,q}} ~= Sigma^{p-q} K^{gr}_A`, directly linking `Cl_8 ~= M_{16}(R)` to `Sigma^8 KO ~= KO`.
  - **Picard Splitting for `KO`-Modules (`Theorem C`):** Restricting `K^{gr}` yields `Pic(Bim(sBan_R)^{fd}) -> Pic(Mod(KO))` inducing an isomorphism on `pi_0, pi_1, pi_2` (`Z/8`, `Z/2`, `Z/2`) and splitting off the bottom 3 Postnikov layers of `Pic(Mod(KO))`.
- **Verification:** `verify_super_k_theory_clifford.py` + `SuperKTheoryClifford.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).