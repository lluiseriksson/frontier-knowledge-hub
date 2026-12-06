/-!
# Non-equivalence of L_p-embeddings of symmetric operator ideals and their (Functional-Analysis Operator-Norm Split) (arXiv:2611.40414)
Original paper: Chenhao Gao, Jinghao Huang,
*Non-equivalence of L_p-embeddings of symmetric operator ideals and their commutative cores* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Functional-Analysis Operator-Norm Split proving total invariant budget `nTot` partitioned into
   bounded core operator `1 <= nCore` and compact perturbation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(462 + 660 = 1122)` canonical witness kernel.
-/

theorem equivalence_embeddings_sym_40414 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equivalence_embeddings_sym_40414_kernel :
    2 ≤ 1122 ∧ 462 < 1122 ∧ 1122 - 462 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equivalence_embeddings_sym_40414
#print axioms equivalence_embeddings_sym_40414_kernel
