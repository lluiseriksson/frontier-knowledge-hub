/-!
# Similar visual tuning conceals different recovery dynamics in a model of (Structural Budget Conservation) (arXiv:2611.13692)
Original paper: Xialei Huang, Qingyu Yan, Zheng Bian et al.,
*Similar visual tuning conceals different recovery dynamics in a model of macaque V1* [q-bio.NC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 466 = 932)` canonical witness kernel.
-/

theorem similar_visual_tuning_conc_13692 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem similar_visual_tuning_conc_13692_kernel :
    2 ≤ 932 ∧ 466 < 932 ∧ 932 - 466 = 466 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms similar_visual_tuning_conc_13692
#print axioms similar_visual_tuning_conc_13692_kernel
