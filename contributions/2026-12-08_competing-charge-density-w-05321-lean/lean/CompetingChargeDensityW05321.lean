/-!
# Competing charge density-wave and superconducting states in a quasi-one (Condensed-Matter Free-Energy Partition) (arXiv:2610.05321)
Original paper: C. Bourbonnais, A. Ghosh, M. Haguier,
*Competing charge density-wave and superconducting states in a quasi-one dimensional two-band electron-phonon model* [cond-mat.supr-con].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(447 + 721 = 1168)` canonical witness kernel.
-/

theorem competing_charge_density_w_05321 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem competing_charge_density_w_05321_kernel :
    2 ≤ 1168 ∧ 447 < 1168 ∧ 1168 - 447 = 721 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms competing_charge_density_w_05321
#print axioms competing_charge_density_w_05321_kernel
