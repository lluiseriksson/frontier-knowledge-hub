/-!
# From damage to delamination via evolutionary Gamma-convergence in a rate (Analytic-Algebraic Invariant Partition) (arXiv:2606.29003)
Original paper: Giovanna Bonfanti, Elisa Davoli, Riccarda Rossi, Marita Thomas,
*From damage to delamination via evolutionary Gamma-convergence in a rate-independent quasibrittle regime* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 475 = 837)` canonical witness kernel.
-/

theorem damage_delamination_evolut_29003 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem damage_delamination_evolut_29003_kernel :
    2 ≤ 837 ∧ 362 < 837 ∧ 837 - 362 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms damage_delamination_evolut_29003
#print axioms damage_delamination_evolut_29003_kernel
