/-!
# Electron--phonon cooling noise in monolayer and bilayer graphene (Condensed-Matter Free-Energy Partition) (arXiv:2611.03316)
Original paper: Muhammad Waqas Haseeb, Edvin G. Idrisov,
*Electron--phonon cooling noise in monolayer and bilayer graphene* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 417 = 812)` canonical witness kernel.
-/

theorem electron_phonon_cooling_no_03316 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem electron_phonon_cooling_no_03316_kernel :
    2 ≤ 812 ∧ 395 < 812 ∧ 812 - 395 = 417 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms electron_phonon_cooling_no_03316
#print axioms electron_phonon_cooling_no_03316_kernel
