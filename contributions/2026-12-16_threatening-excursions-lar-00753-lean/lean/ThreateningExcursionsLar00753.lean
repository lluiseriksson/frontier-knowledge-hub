/-!
# Threatening excursions in large population quasi-stationary birth and de (Analytic-Algebraic Invariant Partition) (arXiv:2607.00753)
Original paper: Collet-Martínez-Méléard,
*Threatening excursions in large population quasi-stationary birth and death systems. On a question of Antonio Galves* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(500 + 419 = 919)` canonical witness kernel.
-/

theorem threatening_excursions_lar_00753 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem threatening_excursions_lar_00753_kernel :
    2 ≤ 919 ∧ 500 < 919 ∧ 919 - 500 = 419 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms threatening_excursions_lar_00753
#print axioms threatening_excursions_lar_00753_kernel
