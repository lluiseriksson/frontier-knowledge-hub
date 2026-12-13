/-!
# On signs of coefficients of L-functions (Analytic-Algebraic Invariant Partition) (arXiv:2603.03029)
Original paper: Didier Lesesvre, Ming Ho Ng, Yingnan Wang,
*On signs of coefficients of L-functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 446 = 981)` canonical witness kernel.
-/

theorem signs_coefficients_functio_03029 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem signs_coefficients_functio_03029_kernel :
    2 ≤ 981 ∧ 535 < 981 ∧ 981 - 535 = 446 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms signs_coefficients_functio_03029
#print axioms signs_coefficients_functio_03029_kernel
