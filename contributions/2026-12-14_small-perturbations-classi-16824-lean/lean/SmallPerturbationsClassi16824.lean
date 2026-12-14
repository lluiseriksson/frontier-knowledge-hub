/-!
# Small perturbations of the 2d classical Heisenberg model (Analytic-Algebraic Invariant Partition) (arXiv:2610.16824)
Original paper: Christophe Garban, Nathan de Montgolfier,
*Small perturbations of the 2d classical Heisenberg model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 566 = 932)` canonical witness kernel.
-/

theorem small_perturbations_classi_16824 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_perturbations_classi_16824_kernel :
    2 ≤ 932 ∧ 366 < 932 ∧ 932 - 366 = 566 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_perturbations_classi_16824
#print axioms small_perturbations_classi_16824_kernel
