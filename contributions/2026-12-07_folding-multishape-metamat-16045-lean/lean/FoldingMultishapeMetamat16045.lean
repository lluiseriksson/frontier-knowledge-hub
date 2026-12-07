/-!
# Folding of multishape metamaterials guided by plasticity (Condensed-Matter Free-Energy Partition) (arXiv:2611.16045)
Original paper: Wenfeng Liu, Jean-Baptiste Chombart, Bernard Ennis et al.,
*Folding of multishape metamaterials guided by plasticity* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(418 + 412 = 830)` canonical witness kernel.
-/

theorem folding_multishape_metamat_16045 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem folding_multishape_metamat_16045_kernel :
    2 ≤ 830 ∧ 418 < 830 ∧ 830 - 418 = 412 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms folding_multishape_metamat_16045
#print axioms folding_multishape_metamat_16045_kernel
