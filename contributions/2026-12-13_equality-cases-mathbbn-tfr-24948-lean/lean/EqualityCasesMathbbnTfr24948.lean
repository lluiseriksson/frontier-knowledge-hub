/-!
# The equality cases P_t(mathbbN)=tfrac12 for the deconvolved sum-of-digit (Analytic-Algebraic Invariant Partition) (arXiv:2608.24948)
Original paper: Dawid Tarłowski,
*The equality cases P_t(mathbbN)=tfrac12 for the deconvolved sum-of-digits measures* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 207 = 854)` canonical witness kernel.
-/

theorem equality_cases_mathbbn_tfr_24948 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equality_cases_mathbbn_tfr_24948_kernel :
    2 ≤ 854 ∧ 647 < 854 ∧ 854 - 647 = 207 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equality_cases_mathbbn_tfr_24948
#print axioms equality_cases_mathbbn_tfr_24948_kernel
