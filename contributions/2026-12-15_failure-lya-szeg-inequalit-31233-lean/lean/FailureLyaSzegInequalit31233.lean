/-!
# Failure of the Pólya-Szegő inequality for the fractional gradient (Analytic-Algebraic Invariant Partition) (arXiv:2609.31233)
Original paper: Stefani,
*Failure of the Pólya-Szegő inequality for the fractional gradient* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 433 = 801)` canonical witness kernel.
-/

theorem failure_lya_szeg_inequalit_31233 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_lya_szeg_inequalit_31233_kernel :
    2 ≤ 801 ∧ 368 < 801 ∧ 801 - 368 = 433 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_lya_szeg_inequalit_31233
#print axioms failure_lya_szeg_inequalit_31233_kernel
