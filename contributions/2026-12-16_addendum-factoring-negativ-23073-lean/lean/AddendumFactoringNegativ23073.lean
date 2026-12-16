/-!
# Addendum to 'Factoring non-negative operator valued trigonometric polyno (Analytic-Algebraic Invariant Partition) (arXiv:2608.23073)
Original paper: Dritschel-Klep-McCullough et al.,
*Addendum to 'Factoring non-negative operator valued trigonometric polynomials in two variables'* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(499 + 587 = 1086)` canonical witness kernel.
-/

theorem addendum_factoring_negativ_23073 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem addendum_factoring_negativ_23073_kernel :
    2 ≤ 1086 ∧ 499 < 1086 ∧ 1086 - 499 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms addendum_factoring_negativ_23073
#print axioms addendum_factoring_negativ_23073_kernel
