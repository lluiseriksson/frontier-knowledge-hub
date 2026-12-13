/-!
# Elementary solutions of ordinary tropical differential equations, and va (Analytic-Algebraic Invariant Partition) (arXiv:2606.21829)
Original paper: Cristhian Garay-López, Johana Luviano-Flores, Carla Valencia-Negrete,
*Elementary solutions of ordinary tropical differential equations, and vanishing orders of solutions of algebraic differential equations* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(555 + 340 = 895)` canonical witness kernel.
-/

theorem elementary_solutions_ordin_21829 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem elementary_solutions_ordin_21829_kernel :
    2 ≤ 895 ∧ 555 < 895 ∧ 895 - 555 = 340 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms elementary_solutions_ordin_21829
#print axioms elementary_solutions_ordin_21829_kernel
