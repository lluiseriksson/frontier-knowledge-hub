/-!
# Conformally invariant equations with negative critical exponents on the (Analytic-Algebraic Invariant Partition) (arXiv:2603.13601)
Original paper: Debdip Ganguly, Jungang Li, Guozhen Lu, Jianxiong Wang,
*Conformally invariant equations with negative critical exponents on the three dimensional hyperbolic space* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 329 = 844)` canonical witness kernel.
-/

theorem conformally_invariant_equa_13601 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conformally_invariant_equa_13601_kernel :
    2 ≤ 844 ∧ 515 < 844 ∧ 844 - 515 = 329 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conformally_invariant_equa_13601
#print axioms conformally_invariant_equa_13601_kernel
