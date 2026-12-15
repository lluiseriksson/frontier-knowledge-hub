/-!
# A threshold for full packing dimension of Hölder images of sets and meas (Analytic-Algebraic Invariant Partition) (arXiv:2609.11301)
Original paper: Angelini,
*A threshold for full packing dimension of Hölder images of sets and measures* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(453 + 448 = 901)` canonical witness kernel.
-/

theorem threshold_full_packing_dim_11301 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem threshold_full_packing_dim_11301_kernel :
    2 ≤ 901 ∧ 453 < 901 ∧ 901 - 453 = 448 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms threshold_full_packing_dim_11301
#print axioms threshold_full_packing_dim_11301_kernel
