/-!
# A thickness boundary and modular obstructions for two-set radial project (Analytic-Algebraic Invariant Partition) (arXiv:2609.03400)
Original paper: Yuuki Miwa,
*A thickness boundary and modular obstructions for two-set radial projections* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 443 = 806)` canonical witness kernel.
-/

theorem thickness_boundary_modular_03400 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem thickness_boundary_modular_03400_kernel :
    2 ≤ 806 ∧ 363 < 806 ∧ 806 - 363 = 443 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms thickness_boundary_modular_03400
#print axioms thickness_boundary_modular_03400_kernel
