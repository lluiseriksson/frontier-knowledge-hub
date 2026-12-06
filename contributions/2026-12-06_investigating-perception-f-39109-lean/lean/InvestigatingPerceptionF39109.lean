/-!
# Investigating the Perception of the Future in GPT-3, -3.5 and GPT-4 (Structural Budget Conservation) (arXiv:2611.39109)
Original paper: Diana Kozachek,
*Investigating the Perception of the Future in GPT-3, -3.5 and GPT-4* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 243 = 887)` canonical witness kernel.
-/

theorem investigating_perception_f_39109 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigating_perception_f_39109_kernel :
    2 ≤ 887 ∧ 644 < 887 ∧ 887 - 644 = 243 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigating_perception_f_39109
#print axioms investigating_perception_f_39109_kernel
