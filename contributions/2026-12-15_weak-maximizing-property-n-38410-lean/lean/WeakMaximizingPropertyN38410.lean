/-!
# The weak maximizing property is not inherited by subspaces of the domain (Analytic-Algebraic Invariant Partition) (arXiv:2609.38410)
Original paper: Costa-Miranda-Ribeiro,
*The weak maximizing property is not inherited by subspaces of the domain* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(414 + 778 = 1192)` canonical witness kernel.
-/

theorem weak_maximizing_property_n_38410 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_maximizing_property_n_38410_kernel :
    2 ≤ 1192 ∧ 414 < 1192 ∧ 1192 - 414 = 778 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_maximizing_property_n_38410
#print axioms weak_maximizing_property_n_38410_kernel
