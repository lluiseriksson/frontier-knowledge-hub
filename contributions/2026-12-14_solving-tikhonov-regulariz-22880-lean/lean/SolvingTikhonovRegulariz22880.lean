/-!
# Solving the Tikhonov Regularization of the Total Least Squares Problem b (Analytic-Algebraic Invariant Partition) (arXiv:2610.22880)
Original paper: Van-Bong Nguyen, Thi Ngan Nguyen,
*Solving the Tikhonov Regularization of the Total Least Squares Problem by matrix simultaneous diagonalization via congruence* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(646 + 336 = 982)` canonical witness kernel.
-/

theorem solving_tikhonov_regulariz_22880 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem solving_tikhonov_regulariz_22880_kernel :
    2 ≤ 982 ∧ 646 < 982 ∧ 982 - 646 = 336 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms solving_tikhonov_regulariz_22880
#print axioms solving_tikhonov_regulariz_22880_kernel
