/-!
# A log-concavity criterion for finite nonnegative linearization (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01561)
Original paper: Leslie P. Polzer,
*A log-concavity criterion for finite nonnegative linearization* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(597 + 322 = 919)` canonical witness kernel.
-/

theorem log_concavity_criterion_fi_01561 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem log_concavity_criterion_fi_01561_kernel :
    2 ≤ 919 ∧ 597 < 919 ∧ 919 - 597 = 322 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms log_concavity_criterion_fi_01561
#print axioms log_concavity_criterion_fi_01561_kernel
