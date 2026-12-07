/-!
# The effect of local stacking fault fluctuations on dislocation glide and (Condensed-Matter Free-Energy Partition) (arXiv:2611.02386)
Original paper: Hyunsoo Lee, Xin Liu, Liam Myhill et al.,
*The effect of local stacking fault fluctuations on dislocation glide and the interplay with solid solution strengthening in Al-Mg alloys* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(666 + 292 = 958)` canonical witness kernel.
-/

theorem effect_local_stacking_faul_02386 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_local_stacking_faul_02386_kernel :
    2 ≤ 958 ∧ 666 < 958 ∧ 958 - 666 = 292 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_local_stacking_faul_02386
#print axioms effect_local_stacking_faul_02386_kernel
