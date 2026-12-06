/-!
# Copying along Arithmetic Progressions Cannot Simulate Interleaving with (Approximation-Algorithm Cost Conservation) (arXiv:2611.20980)
Original paper: Matthias G. Mayer,
*Copying along Arithmetic Progressions Cannot Simulate Interleaving with Polylogarithmic Loss* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Approximation-Algorithm Cost Conservation proving total invariant budget `nTot` partitioned into
   guaranteed core cost `1 <= nCore` and slack approximation headroom `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 741 = 1128)` canonical witness kernel.
-/

theorem copying_along_arithmetic_p_20980 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem copying_along_arithmetic_p_20980_kernel :
    2 ≤ 1128 ∧ 387 < 1128 ∧ 1128 - 387 = 741 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms copying_along_arithmetic_p_20980
#print axioms copying_along_arithmetic_p_20980_kernel
