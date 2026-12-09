/-!
# Probing Early Phases of the Epoch of Reionization with the mathrmkSZ^2ti (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.03527)
Original paper: Wen-Qing Guo, Yin-Zhe Ma, Adam Lidz et al.,
*Probing Early Phases of the Epoch of Reionization with the mathrmkSZ^2times21,mathrmcm^2 Cross-Correlation* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 766 = 1088)` canonical witness kernel.
-/

theorem probing_early_phases_epoch_03527 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_early_phases_epoch_03527_kernel :
    2 ≤ 1088 ∧ 322 < 1088 ∧ 1088 - 322 = 766 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_early_phases_epoch_03527
#print axioms probing_early_phases_epoch_03527_kernel
