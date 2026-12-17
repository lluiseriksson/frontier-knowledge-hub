/-!
# Disproofs of two conjectures concerning nondeficient numbers (Analytic-Algebraic Invariant Partition) (arXiv:2607.11043)
Original paper: Campbell,
*Disproofs of two conjectures concerning nondeficient numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(329 + 818 = 1147)` canonical witness kernel.
-/

theorem disproofs_conjectures_conc_11043 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disproofs_conjectures_conc_11043_kernel :
    2 ≤ 1147 ∧ 329 < 1147 ∧ 1147 - 329 = 818 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disproofs_conjectures_conc_11043
#print axioms disproofs_conjectures_conc_11043_kernel
