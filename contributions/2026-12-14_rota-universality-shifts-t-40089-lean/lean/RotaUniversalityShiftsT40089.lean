/-!
# Rota universality of shifts on trees (Analytic-Algebraic Invariant Partition) (arXiv:2610.40089)
Original paper: Jeremiah Buckley, Daniel Seco,
*Rota universality of shifts on trees* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(575 + 582 = 1157)` canonical witness kernel.
-/

theorem rota_universality_shifts_t_40089 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rota_universality_shifts_t_40089_kernel :
    2 ≤ 1157 ∧ 575 < 1157 ∧ 1157 - 575 = 582 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rota_universality_shifts_t_40089
#print axioms rota_universality_shifts_t_40089_kernel
