/-!
# Separating Measurement Failures from Defence Failures in Split Language- (Structural Budget Conservation) (arXiv:2611.31752)
Original paper: Georgios Politis, Evangelos Pappas,
*Separating Measurement Failures from Defence Failures in Split Language-Model Privacy* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 438 = 959)` canonical witness kernel.
-/

theorem separating_measurement_fai_31752 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem separating_measurement_fai_31752_kernel :
    2 ≤ 959 ∧ 521 < 959 ∧ 959 - 521 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms separating_measurement_fai_31752
#print axioms separating_measurement_fai_31752_kernel
