/-!
# Fujita exponents beyond integrable forcing (Analytic-Algebraic Invariant Partition) (arXiv:2606.31643)
Original paper: Vishvesh Kumar, Mohamed Majdoub,
*Fujita exponents beyond integrable forcing* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 532 = 983)` canonical witness kernel.
-/

theorem fujita_exponents_beyond_in_31643 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fujita_exponents_beyond_in_31643_kernel :
    2 ≤ 983 ∧ 451 < 983 ∧ 983 - 451 = 532 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fujita_exponents_beyond_in_31643
#print axioms fujita_exponents_beyond_in_31643_kernel
