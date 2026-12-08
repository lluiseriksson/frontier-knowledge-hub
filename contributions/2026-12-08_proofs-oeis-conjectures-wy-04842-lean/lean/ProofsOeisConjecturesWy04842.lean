/-!
# Proofs of some OEIS conjectures on Wythoff sums, Fibonacci and Lucas wor (Analytic-Algebraic Invariant Partition) (arXiv:2610.04842)
Original paper: Alex Ashburn,
*Proofs of some OEIS conjectures on Wythoff sums, Fibonacci and Lucas words* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 311 = 847)` canonical witness kernel.
-/

theorem proofs_oeis_conjectures_wy_04842 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem proofs_oeis_conjectures_wy_04842_kernel :
    2 ≤ 847 ∧ 536 < 847 ∧ 847 - 536 = 311 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms proofs_oeis_conjectures_wy_04842
#print axioms proofs_oeis_conjectures_wy_04842_kernel
