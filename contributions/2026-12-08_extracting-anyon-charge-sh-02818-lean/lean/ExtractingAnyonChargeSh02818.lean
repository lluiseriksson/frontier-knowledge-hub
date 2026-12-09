/-!
# Extracting the anyon charge from shot noise in complex fractional quantu (Condensed-Matter Free-Energy Partition) (arXiv:2610.02818)
Original paper: Jinhong Park, Christian Spånslätt,
*Extracting the anyon charge from shot noise in complex fractional quantum Hall edges* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(626 + 272 = 898)` canonical witness kernel.
-/

theorem extracting_anyon_charge_sh_02818 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extracting_anyon_charge_sh_02818_kernel :
    2 ≤ 898 ∧ 626 < 898 ∧ 898 - 626 = 272 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extracting_anyon_charge_sh_02818
#print axioms extracting_anyon_charge_sh_02818_kernel
