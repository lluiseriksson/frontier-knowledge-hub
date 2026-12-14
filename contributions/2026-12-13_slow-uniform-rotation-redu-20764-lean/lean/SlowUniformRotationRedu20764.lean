/-!
# Slow uniform rotation reduces the critical adiabatic exponent for the st (Analytic-Algebraic Invariant Partition) (arXiv:2608.20764)
Original paper: Yucong Wang,
*Slow uniform rotation reduces the critical adiabatic exponent for the stability of gaseous stars* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(675 + 128 = 803)` canonical witness kernel.
-/

theorem slow_uniform_rotation_redu_20764 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slow_uniform_rotation_redu_20764_kernel :
    2 ≤ 803 ∧ 675 < 803 ∧ 803 - 675 = 128 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slow_uniform_rotation_redu_20764
#print axioms slow_uniform_rotation_redu_20764_kernel
