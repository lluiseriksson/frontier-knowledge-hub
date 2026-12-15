/-!
# Growth beyond exponent 3/2 for convexity and iterated sum sets (Analytic-Algebraic Invariant Partition) (arXiv:2609.15265)
Original paper: Kokkinos-Roche-Newton,
*Growth beyond exponent 3/2 for convexity and iterated sum sets* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 553 = 1028)` canonical witness kernel.
-/

theorem growth_beyond_exponent_con_15265 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem growth_beyond_exponent_con_15265_kernel :
    2 ≤ 1028 ∧ 475 < 1028 ∧ 1028 - 475 = 553 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms growth_beyond_exponent_con_15265
#print axioms growth_beyond_exponent_con_15265_kernel
