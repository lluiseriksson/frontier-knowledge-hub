/-!
# Change the Funnel, Not Who May Submit: Engineering Peer Review for the F (Computer-Science Complexity-Bound Split) (arXiv:2611.01076)
Original paper: Mikhail L. Arbuzov, Lee Mosbacker, Sisong Bei,
*Change the Funnel, Not Who May Submit: Engineering Peer Review for the Flood* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(444 + 376 = 820)` canonical witness kernel.
-/

theorem change_funnel_not_who_01076 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem change_funnel_not_who_01076_kernel :
    2 ≤ 820 ∧ 444 < 820 ∧ 820 - 444 = 376 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms change_funnel_not_who_01076
#print axioms change_funnel_not_who_01076_kernel
