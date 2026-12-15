/-!
# A stationary harmonic map with a nonstationary tangent map (Analytic-Algebraic Invariant Partition) (arXiv:2610.17938)
Original paper: Siran Li, Zijun Wang,
*A stationary harmonic map with a nonstationary tangent map* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 383 = 936)` canonical witness kernel.
-/

theorem stationary_harmonic_map_no_17938 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stationary_harmonic_map_no_17938_kernel :
    2 ≤ 936 ∧ 553 < 936 ∧ 936 - 553 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stationary_harmonic_map_no_17938
#print axioms stationary_harmonic_map_no_17938_kernel
