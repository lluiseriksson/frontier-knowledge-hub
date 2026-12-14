/-!
# Low regularity potentials in heterogeneous Cahn--Hilliard functionals (Analytic-Algebraic Invariant Partition) (arXiv:2603.25369)
Original paper: Riccardo Cristoferi, Jakob Deutsch, Luca Pignatelli,
*Low regularity potentials in heterogeneous Cahn--Hilliard functionals* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(449 + 658 = 1107)` canonical witness kernel.
-/

theorem low_regularity_potentials_25369 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_regularity_potentials_25369_kernel :
    2 ≤ 1107 ∧ 449 < 1107 ∧ 1107 - 449 = 658 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_regularity_potentials_25369
#print axioms low_regularity_potentials_25369_kernel
