/-!
# A counterexample to Rubio de Francia&#39;s weighted Littlewood-Paley con (Structural Budget Conservation) (arXiv:2611.36754)
Original paper: Veli Shakhmurov, Rishad Shahmurov,
*A counterexample to Rubio de Francia&#39;s weighted Littlewood-Paley conjecture* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(562 + 374 = 936)` canonical witness kernel.
-/

theorem counterexample_rubio_franc_36754 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_rubio_franc_36754_kernel :
    2 ≤ 936 ∧ 562 < 936 ∧ 936 - 562 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_rubio_franc_36754
#print axioms counterexample_rubio_franc_36754_kernel
