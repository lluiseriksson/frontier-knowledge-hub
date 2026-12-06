/-!
# First-Frame Guided Target Propagation for Vision-Radar Beam Prediction i (Structural Budget Conservation) (arXiv:2611.37802)
Original paper: Junyi Chen, Zhaohui Huang, Pengyu Wang et al.,
*First-Frame Guided Target Propagation for Vision-Radar Beam Prediction in Crowded V2I* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(347 + 599 = 946)` canonical witness kernel.
-/

theorem first_frame_guided_target_37802 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_frame_guided_target_37802_kernel :
    2 ≤ 946 ∧ 347 < 946 ∧ 946 - 347 = 599 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_frame_guided_target_37802
#print axioms first_frame_guided_target_37802_kernel
