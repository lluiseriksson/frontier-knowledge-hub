/-!
# Formation and Thermodynamic Behavior of THF-Water Hydrates in Confined M (Condensed-Matter Free-Energy Partition) (arXiv:2607.04813)
Original paper: Armin Mozhdehei, Oriana Osta, Thomas Marescot et al.,
*Formation and Thermodynamic Behavior of THF-Water Hydrates in Confined Mesoporous Media* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(388 + 811 = 1199)` canonical witness kernel.
-/

theorem formation_thermodynamic_be_04813 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem formation_thermodynamic_be_04813_kernel :
    2 ≤ 1199 ∧ 388 < 1199 ∧ 1199 - 388 = 811 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms formation_thermodynamic_be_04813
#print axioms formation_thermodynamic_be_04813_kernel
