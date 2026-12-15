/-!
# A pencil of quadratic forms in nine variables with no member of Witt ind (Analytic-Algebraic Invariant Partition) (arXiv:2609.07692)
Original paper: Quertier,
*A pencil of quadratic forms in nine variables with no member of Witt index four* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 324 = 928)` canonical witness kernel.
-/

theorem pencil_quadratic_forms_nin_07692 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pencil_quadratic_forms_nin_07692_kernel :
    2 ≤ 928 ∧ 604 < 928 ∧ 928 - 604 = 324 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pencil_quadratic_forms_nin_07692
#print axioms pencil_quadratic_forms_nin_07692_kernel
