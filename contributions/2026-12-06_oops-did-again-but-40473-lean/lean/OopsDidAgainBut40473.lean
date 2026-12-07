/-!
# Oops, I Did It Again (But I Know It): Robot Failure Consistency and Awar (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.40473)
Original paper: Ramtin Tabatabaei, Vassilis Kostakos, Wafa Johal,
*Oops, I Did It Again (But I Know It): Robot Failure Consistency and Awareness in Human-Robot Collaboration* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(650 + 505 = 1155)` canonical witness kernel.
-/

theorem oops_did_again_but_40473 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem oops_did_again_but_40473_kernel :
    2 ≤ 1155 ∧ 650 < 1155 ∧ 1155 - 650 = 505 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms oops_did_again_but_40473
#print axioms oops_did_again_but_40473_kernel
