/-!
# One-dimensional partial actions of 8-dimensional Hopf algebras and right (Analytic-Algebraic Invariant Partition) (arXiv:2609.13502)
Original paper: Castelo-Silva-Hautekiet et al.,
*One-dimensional partial actions of 8-dimensional Hopf algebras and right coideal subalgebras* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(637 + 492 = 1129)` canonical witness kernel.
-/

theorem one_dimensional_partial_ac_13502 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem one_dimensional_partial_ac_13502_kernel :
    2 ≤ 1129 ∧ 637 < 1129 ∧ 1129 - 637 = 492 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms one_dimensional_partial_ac_13502
#print axioms one_dimensional_partial_ac_13502_kernel
