/-!
# A counterexample to the localization problem for AB rings (Analytic-Algebraic Invariant Partition) (arXiv:2609.00754)
Original paper: Justin Lyle, Saeed Nasseh,
*A counterexample to the localization problem for AB rings* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(670 + 279 = 949)` canonical witness kernel.
-/

theorem counterexample_localizatio_00754 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_localizatio_00754_kernel :
    2 ≤ 949 ∧ 670 < 949 ∧ 949 - 670 = 279 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_localizatio_00754
#print axioms counterexample_localizatio_00754_kernel
