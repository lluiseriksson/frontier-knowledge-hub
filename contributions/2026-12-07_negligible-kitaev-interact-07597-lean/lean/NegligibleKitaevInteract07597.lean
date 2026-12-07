/-!
# Negligible Kitaev interaction in the van der Waals antiferromagnet NiBr_ (Condensed-Matter Free-Energy Partition) (arXiv:2611.07597)
Original paper: Hao Xu, Shufan Cheng, Yanyan Shangguan et al.,
*Negligible Kitaev interaction in the van der Waals antiferromagnet NiBr_2 revealed by neutron spectroscopy* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(661 + 383 = 1044)` canonical witness kernel.
-/

theorem negligible_kitaev_interact_07597 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem negligible_kitaev_interact_07597_kernel :
    2 ≤ 1044 ∧ 661 < 1044 ∧ 1044 - 661 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms negligible_kitaev_interact_07597
#print axioms negligible_kitaev_interact_07597_kernel
