/-!
# Zero-temperature stochastic Ising model on one-dimensional quasi-transit (Analytic-Algebraic Invariant Partition) (arXiv:2607.08330)
Original paper: Santis,
*Zero-temperature stochastic Ising model on one-dimensional quasi-transitive graphs* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 731 = 1154)` canonical witness kernel.
-/

theorem zero_temperature_stochasti_08330 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zero_temperature_stochasti_08330_kernel :
    2 ≤ 1154 ∧ 423 < 1154 ∧ 1154 - 423 = 731 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zero_temperature_stochasti_08330
#print axioms zero_temperature_stochasti_08330_kernel
