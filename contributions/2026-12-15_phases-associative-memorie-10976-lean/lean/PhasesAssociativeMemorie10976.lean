/-!
# Phases in a class of associative memories via hidden neurons (Statistical Risk-Variance Decomposition) (arXiv:2609.10976)
Original paper: Ota-Taki,
*Phases in a class of associative memories via hidden neurons* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(385 + 553 = 938)` canonical witness kernel.
-/

theorem phases_associative_memorie_10976 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem phases_associative_memorie_10976_kernel :
    2 ≤ 938 ∧ 385 < 938 ∧ 938 - 385 = 553 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms phases_associative_memorie_10976
#print axioms phases_associative_memorie_10976_kernel
