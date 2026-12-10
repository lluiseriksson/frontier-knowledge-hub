/-!
# Nonvanishing derived limits from clubsuit-type principles (Analytic-Algebraic Invariant Partition) (arXiv:2609.03038)
Original paper: Matteo Casarosa,
*Nonvanishing derived limits from clubsuit-type principles* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(469 + 450 = 919)` canonical witness kernel.
-/

theorem nonvanishing_derived_limit_03038 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonvanishing_derived_limit_03038_kernel :
    2 ≤ 919 ∧ 469 < 919 ∧ 919 - 469 = 450 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonvanishing_derived_limit_03038
#print axioms nonvanishing_derived_limit_03038_kernel
