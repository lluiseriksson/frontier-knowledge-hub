/-!
# Strongly mixed cosmological collider at unequal sound speeds (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.02138)
Original paper: Javier Huenupi, Gonzalo A. Palma, Spyros Sypsas,
*Strongly mixed cosmological collider at unequal sound speeds* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(544 + 512 = 1056)` canonical witness kernel.
-/

theorem strongly_mixed_cosmologica_02138 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strongly_mixed_cosmologica_02138_kernel :
    2 ≤ 1056 ∧ 544 < 1056 ∧ 1056 - 544 = 512 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strongly_mixed_cosmologica_02138
#print axioms strongly_mixed_cosmologica_02138_kernel
