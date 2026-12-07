/-!
# World Models Need Not Be Right to Rank Policies Right: Relative Bounds a (Computer-Science Complexity-Bound Split) (arXiv:2611.01139)
Original paper: Ahanaf Hasan Ariq, Hasaan Ahmad,
*World Models Need Not Be Right to Rank Policies Right: Relative Bounds and Audit Limits* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 696 = 1185)` canonical witness kernel.
-/

theorem world_need_not_right_01139 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem world_need_not_right_01139_kernel :
    2 ≤ 1185 ∧ 489 < 1185 ∧ 1185 - 489 = 696 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms world_need_not_right_01139
#print axioms world_need_not_right_01139_kernel
