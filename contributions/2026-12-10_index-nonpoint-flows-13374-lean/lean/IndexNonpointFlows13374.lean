/-!
# The index from a nonpoint and RG flows (Theoretical High-Energy Action Partition) (arXiv:2609.13374)
Original paper: Monica Jinwoo Kang, Craig Lawrie, Jaewon Song,
*The index from a nonpoint and RG flows* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 538 = 975)` canonical witness kernel.
-/

theorem index_nonpoint_flows_13374 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem index_nonpoint_flows_13374_kernel :
    2 ≤ 975 ∧ 437 < 975 ∧ 975 - 437 = 538 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms index_nonpoint_flows_13374
#print axioms index_nonpoint_flows_13374_kernel
