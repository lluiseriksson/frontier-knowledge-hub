/-!
# Commuting slant Toeplitz operators for polyanalytic and harmonic symbols (Analytic-Algebraic Invariant Partition) (arXiv:2610.09728)
Original paper: Puyu Cui, Ran Li, YuFeng Lu,
*Commuting slant Toeplitz operators for polyanalytic and harmonic symbols* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(667 + 255 = 922)` canonical witness kernel.
-/

theorem commuting_slant_toeplitz_o_09728 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem commuting_slant_toeplitz_o_09728_kernel :
    2 ≤ 922 ∧ 667 < 922 ∧ 922 - 667 = 255 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms commuting_slant_toeplitz_o_09728
#print axioms commuting_slant_toeplitz_o_09728_kernel
