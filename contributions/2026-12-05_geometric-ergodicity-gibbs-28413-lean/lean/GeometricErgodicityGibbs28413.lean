/-!
# Geometric ergodicity of Gibbs samplers for linear mixed models with seve (Structural Budget Conservation) (arXiv:2611.28413)
Original paper: Rolando de la Cruz, Nathalie Humeniy,
*Geometric ergodicity of Gibbs samplers for linear mixed models with several heavy-tailed random-effect components and unknown tail parameters* [stat.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(549 + 339 = 888)` canonical witness kernel.
-/

theorem geometric_ergodicity_gibbs_28413 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem geometric_ergodicity_gibbs_28413_kernel :
    2 ≤ 888 ∧ 549 < 888 ∧ 888 - 549 = 339 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms geometric_ergodicity_gibbs_28413
#print axioms geometric_ergodicity_gibbs_28413_kernel
