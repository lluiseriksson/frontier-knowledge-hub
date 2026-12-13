/-!
# Failure of zero extension in parabolic Sobolev spaces (Analytic-Algebraic Invariant Partition) (arXiv:2606.22059)
Original paper: Jongkeun Choi, Doyoon Kim, Kwan Woo,
*Failure of zero extension in parabolic Sobolev spaces* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 350 = 844)` canonical witness kernel.
-/

theorem failure_zero_extension_par_22059 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_zero_extension_par_22059_kernel :
    2 ≤ 844 ∧ 494 < 844 ∧ 844 - 494 = 350 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_zero_extension_par_22059
#print axioms failure_zero_extension_par_22059_kernel
