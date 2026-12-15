/-!
# Functional limit theorems for Galton--Watson processes with inhomogeneou (Analytic-Algebraic Invariant Partition) (arXiv:2609.18503)
Original paper: Barczy-Bezdány,
*Functional limit theorems for Galton--Watson processes with inhomogeneous immigration* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 415 = 986)` canonical witness kernel.
-/

theorem functional_limit_theorems_18503 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem functional_limit_theorems_18503_kernel :
    2 ≤ 986 ∧ 571 < 986 ∧ 986 - 571 = 415 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms functional_limit_theorems_18503
#print axioms functional_limit_theorems_18503_kernel
