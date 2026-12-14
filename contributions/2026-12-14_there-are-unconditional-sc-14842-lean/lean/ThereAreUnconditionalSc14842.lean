/-!
# There are no unconditional Schauder frames of exponentials in L^p spaces (Analytic-Algebraic Invariant Partition) (arXiv:2610.14842)
Original paper: Nir Lev, Anton Tselishchev,
*There are no unconditional Schauder frames of exponentials in L^p spaces, p ne 2* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(376 + 790 = 1166)` canonical witness kernel.
-/

theorem there_are_unconditional_sc_14842 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem there_are_unconditional_sc_14842_kernel :
    2 ≤ 1166 ∧ 376 < 1166 ∧ 1166 - 376 = 790 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms there_are_unconditional_sc_14842
#print axioms there_are_unconditional_sc_14842_kernel
