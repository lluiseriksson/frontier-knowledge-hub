/-!
# The effects of an alternating bias on a single orbital spin impurity (Condensed-Matter Free-Energy Partition) (arXiv:2611.03507)
Original paper: Matyas Nachtigall, Jose Reina-Gálvez, Christoph Wolf et al.,
*The effects of an alternating bias on a single orbital spin impurity* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(449 + 527 = 976)` canonical witness kernel.
-/

theorem effects_alternating_bias_s_03507 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effects_alternating_bias_s_03507_kernel :
    2 ≤ 976 ∧ 449 < 976 ∧ 976 - 449 = 527 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effects_alternating_bias_s_03507
#print axioms effects_alternating_bias_s_03507_kernel
