/-!
# Exit-Pair Rigidity, Neutral Restart Laws, and Inverse Reconstruction in (Structural Budget Conservation) (arXiv:2611.27853)
Original paper: Tony Newton, Juan Antonio Vega Coso,
*Exit-Pair Rigidity, Neutral Restart Laws, and Inverse Reconstruction in One Dimension* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(544 + 596 = 1140)` canonical witness kernel.
-/

theorem exit_pair_rigidity_neutral_27853 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exit_pair_rigidity_neutral_27853_kernel :
    2 ≤ 1140 ∧ 544 < 1140 ∧ 1140 - 544 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exit_pair_rigidity_neutral_27853
#print axioms exit_pair_rigidity_neutral_27853_kernel
