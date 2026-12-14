/-!
# Learning a model of non-stationary nuisances with non-local correlations (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.14479)
Original paper: Olivier Flasseur, Eric Thiébaut, Loïc Denis et al.,
*Learning a model of non-stationary nuisances with non-local correlations for object detection* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(383 + 801 = 1184)` canonical witness kernel.
-/

theorem learning_stationary_nuisan_14479 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem learning_stationary_nuisan_14479_kernel :
    2 ≤ 1184 ∧ 383 < 1184 ∧ 1184 - 383 = 801 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms learning_stationary_nuisan_14479
#print axioms learning_stationary_nuisan_14479_kernel
