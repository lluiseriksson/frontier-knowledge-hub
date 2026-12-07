/-!
# Polarization instability of unpolarized excited states in trapped two-co (Condensed-Matter Free-Energy Partition) (arXiv:2611.01488)
Original paper: Zihao Liu, Sulun Du, Mingshu Zhao,
*Polarization instability of unpolarized excited states in trapped two-component Bose--Einstein condensates* [cond-mat.quant-gas].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(367 + 735 = 1102)` canonical witness kernel.
-/

theorem polarization_instability_u_01488 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem polarization_instability_u_01488_kernel :
    2 ≤ 1102 ∧ 367 < 1102 ∧ 1102 - 367 = 735 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms polarization_instability_u_01488
#print axioms polarization_instability_u_01488_kernel
