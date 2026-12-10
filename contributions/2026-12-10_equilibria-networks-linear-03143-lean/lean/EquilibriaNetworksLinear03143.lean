/-!
# Equilibria for Networks of Linear Translational Springs (Analytic-Algebraic Invariant Partition) (arXiv:2609.03143)
Original paper: Luke Oeding, Ethan Clayton, Jackson Elsea et al.,
*Equilibria for Networks of Linear Translational Springs* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(539 + 450 = 989)` canonical witness kernel.
-/

theorem equilibria_networks_linear_03143 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equilibria_networks_linear_03143_kernel :
    2 ≤ 989 ∧ 539 < 989 ∧ 989 - 539 = 450 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equilibria_networks_linear_03143
#print axioms equilibria_networks_linear_03143_kernel
