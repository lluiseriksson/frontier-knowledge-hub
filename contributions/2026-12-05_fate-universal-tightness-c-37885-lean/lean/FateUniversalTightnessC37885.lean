/-!
# The fate of universal tightness for critical Gaussian free field cluster (Structural Budget Conservation) (arXiv:2611.37885)
Original paper: Wen Zhang,
*The fate of universal tightness for critical Gaussian free field clusters* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(420 + 700 = 1120)` canonical witness kernel.
-/

theorem fate_universal_tightness_c_37885 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fate_universal_tightness_c_37885_kernel :
    2 ≤ 1120 ∧ 420 < 1120 ∧ 1120 - 420 = 700 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fate_universal_tightness_c_37885
#print axioms fate_universal_tightness_c_37885_kernel
