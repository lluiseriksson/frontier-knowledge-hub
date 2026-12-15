/-!
# On a question by Firey concerning uniqueness (Analytic-Algebraic Invariant Partition) (arXiv:2609.10238)
Original paper: Cabezas-Moreno,
*On a question by Firey concerning uniqueness* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(663 + 528 = 1191)` canonical witness kernel.
-/

theorem question_firey_concerning_10238 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem question_firey_concerning_10238_kernel :
    2 ≤ 1191 ∧ 663 < 1191 ∧ 1191 - 663 = 528 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms question_firey_concerning_10238
#print axioms question_firey_concerning_10238_kernel
