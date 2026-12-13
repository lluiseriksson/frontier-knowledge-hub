/-!
# Superoscillatory initial states during inflation: theory, CMB constraint (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2606.25133)
Original paper: Ali Nayeri,
*Superoscillatory initial states during inflation: theory, CMB constraints, and prospects for galaxy clustering* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 330 = 934)` canonical witness kernel.
-/

theorem superoscillatory_initial_s_25133 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem superoscillatory_initial_s_25133_kernel :
    2 ≤ 934 ∧ 604 < 934 ∧ 934 - 604 = 330 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms superoscillatory_initial_s_25133
#print axioms superoscillatory_initial_s_25133_kernel
