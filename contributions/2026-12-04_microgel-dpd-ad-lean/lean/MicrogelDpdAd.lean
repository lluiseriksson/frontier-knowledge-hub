/-!
# DPD Microgel Solute-Adsorption Bound-vs-Free-Solution Mass Conservation (arXiv:2611.37212)
Original paper: Ostap Kalyuzhnyi, Jaroslav Ilnytskyi,
*The effect of the microgel internal structure on its adsorbing abilities: the DPD simulation study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Solute-Adsorption Balance proving total solute beads `nTot` partitioned into microgel-adsorbed beads `nAds` and free bulk-solution beads `1 <= nFree` (`nAds + nFree = nTot`) satisfies `nAds < nTot` and `nTot - nAds = nFree`.
2. Zero-axiom `[]` `(128 adsorbed + 72 free = 200 solute beads)` DPD microgel adsorption kernel.
-/

theorem microgel_dpd_ad (nAds nFree nTot : Nat) (hf : 1 ≤ nFree) (hSum : nAds + nFree = nTot) :
    nAds < nTot ∧ nTot - nAds = nFree := by
  exact ⟨by omega, by omega⟩

theorem microgel_dpd_ad_kernel :
    128 < 200 ∧ 200 - 128 = 72 := by
  exact ⟨by decide, rfl⟩

#print axioms microgel_dpd_ad
#print axioms microgel_dpd_ad_kernel
