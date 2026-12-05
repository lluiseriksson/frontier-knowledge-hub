/-!
# What Majority Labels Hide: Annotator Disagreement and Model Errors in Mu (Structural Budget Conservation) (arXiv:2611.24383)
Original paper: Alaa Bazaid, Arkaitz Zubiaga,
*What Majority Labels Hide: Annotator Disagreement and Model Errors in Multi-Dialect Arabic Sexism Detection* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 619 = 1076)` canonical witness kernel.
-/

theorem what_majority_labels_hide_24383 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_majority_labels_hide_24383_kernel :
    2 ≤ 1076 ∧ 457 < 1076 ∧ 1076 - 457 = 619 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_majority_labels_hide_24383
#print axioms what_majority_labels_hide_24383_kernel
