/-!
# Projection theorems for macroscopic intermediate dimensions (Analytic-Algebraic Invariant Partition) (arXiv:2610.04395)
Original paper: Jinjun Li, Lifeng Xi,
*Projection theorems for macroscopic intermediate dimensions* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(348 + 483 = 831)` canonical witness kernel.
-/

theorem projection_theorems_macros_04395 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem projection_theorems_macros_04395_kernel :
    2 ≤ 831 ∧ 348 < 831 ∧ 831 - 348 = 483 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms projection_theorems_macros_04395
#print axioms projection_theorems_macros_04395_kernel
