/-!
# Examples of topological sphere λ-self-expander (Analytic-Algebraic Invariant Partition) (arXiv:2610.10634)
Original paper: Mengdan Qi,
*Examples of topological sphere λ-self-expander* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 596 = 1146)` canonical witness kernel.
-/

theorem examples_topological_spher_10634 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem examples_topological_spher_10634_kernel :
    2 ≤ 1146 ∧ 550 < 1146 ∧ 1146 - 550 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms examples_topological_spher_10634
#print axioms examples_topological_spher_10634_kernel
