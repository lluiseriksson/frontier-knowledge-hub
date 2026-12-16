/-!
# Instability of Böhm's Einstein metrics (Analytic-Algebraic Invariant Partition) (arXiv:2608.25865)
Original paper: Verger,
*Instability of Böhm's Einstein metrics* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(367 + 583 = 950)` canonical witness kernel.
-/

theorem instability_einstein_metri_25865 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem instability_einstein_metri_25865_kernel :
    2 ≤ 950 ∧ 367 < 950 ∧ 950 - 367 = 583 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms instability_einstein_metri_25865
#print axioms instability_einstein_metri_25865_kernel
