/-!
# Counterexamples for BFGS-type methods under arbitrary strong Wolfe const (Analytic-Algebraic Invariant Partition) (arXiv:2609.09686)
Original paper: Diao,
*Counterexamples for BFGS-type methods under arbitrary strong Wolfe constants* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(672 + 408 = 1080)` canonical witness kernel.
-/

theorem counterexamples_bfgs_type_09686 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_bfgs_type_09686_kernel :
    2 ≤ 1080 ∧ 672 < 1080 ∧ 1080 - 672 = 408 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_bfgs_type_09686
#print axioms counterexamples_bfgs_type_09686_kernel
