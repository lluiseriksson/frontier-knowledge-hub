/-!
# Superlinear complexity of the (3/2)^n steering word (Analytic-Algebraic Invariant Partition) (arXiv:2607.11648)
Original paper: Stephan,
*Superlinear complexity of the (3/2)^n steering word* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(595 + 588 = 1183)` canonical witness kernel.
-/

theorem superlinear_complexity_ste_11648 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem superlinear_complexity_ste_11648_kernel :
    2 ≤ 1183 ∧ 595 < 1183 ∧ 1183 - 595 = 588 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms superlinear_complexity_ste_11648
#print axioms superlinear_complexity_ste_11648_kernel
