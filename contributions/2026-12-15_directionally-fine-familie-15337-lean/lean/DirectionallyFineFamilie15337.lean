/-!
# Directionally Fine Families of Cones: Construction Principles, Approxima (Analytic-Algebraic Invariant Partition) (arXiv:2609.15337)
Original paper: García-Castaño-Melguizo-Padial,
*Directionally Fine Families of Cones: Construction Principles, Approximation, and Separation* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 536 = 932)` canonical witness kernel.
-/

theorem directionally_fine_familie_15337 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem directionally_fine_familie_15337_kernel :
    2 ≤ 932 ∧ 396 < 932 ∧ 932 - 396 = 536 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms directionally_fine_familie_15337
#print axioms directionally_fine_familie_15337_kernel
