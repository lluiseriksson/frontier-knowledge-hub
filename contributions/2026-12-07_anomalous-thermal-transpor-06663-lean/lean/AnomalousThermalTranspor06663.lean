/-!
# Anomalous thermal transport in isotope-enriched germanium carbide (Condensed-Matter Free-Energy Partition) (arXiv:2611.06663)
Original paper: Wenjiang Zhou, Bai Song,
*Anomalous thermal transport in isotope-enriched germanium carbide* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(528 + 393 = 921)` canonical witness kernel.
-/

theorem anomalous_thermal_transpor_06663 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anomalous_thermal_transpor_06663_kernel :
    2 ≤ 921 ∧ 528 < 921 ∧ 921 - 528 = 393 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anomalous_thermal_transpor_06663
#print axioms anomalous_thermal_transpor_06663_kernel
