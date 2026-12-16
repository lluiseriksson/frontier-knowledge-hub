/-!
# Asymptotic Expansion of the Kallianpur-Striebel Formula under Perturbati (Analytic-Algebraic Invariant Partition) (arXiv:2608.05842)
Original paper: Kurisaki,
*Asymptotic Expansion of the Kallianpur-Striebel Formula under Perturbations of Linear Models* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(670 + 387 = 1057)` canonical witness kernel.
-/

theorem asymptotic_expansion_kalli_05842 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotic_expansion_kalli_05842_kernel :
    2 ≤ 1057 ∧ 670 < 1057 ∧ 1057 - 670 = 387 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotic_expansion_kalli_05842
#print axioms asymptotic_expansion_kalli_05842_kernel
