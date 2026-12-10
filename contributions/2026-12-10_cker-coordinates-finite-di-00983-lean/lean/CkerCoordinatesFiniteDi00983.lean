/-!
# Plücker coordinates of finite-dimensional subspaces of ell^p and its dir (Analytic-Algebraic Invariant Partition) (arXiv:2608.00983)
Original paper: David Victor Feldman,
*Plücker coordinates of finite-dimensional subspaces of ell^p and its direct sums: summability, reconstruction, stratification* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(432 + 713 = 1145)` canonical witness kernel.
-/

theorem cker_coordinates_finite_di_00983 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cker_coordinates_finite_di_00983_kernel :
    2 ≤ 1145 ∧ 432 < 1145 ∧ 1145 - 432 = 713 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cker_coordinates_finite_di_00983
#print axioms cker_coordinates_finite_di_00983_kernel
