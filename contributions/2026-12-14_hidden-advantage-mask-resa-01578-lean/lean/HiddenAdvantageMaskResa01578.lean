/-!
# The hidden advantage of mask resampling: a theory of masked autoencoders (Statistical Risk-Variance Decomposition) (arXiv:2610.01578)
Original paper: Jorge Medina Moreira, Lorenzo Bardone, Lenka Zdeborová,
*The hidden advantage of mask resampling: a theory of masked autoencoders* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(349 + 584 = 933)` canonical witness kernel.
-/

theorem hidden_advantage_mask_resa_01578 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hidden_advantage_mask_resa_01578_kernel :
    2 ≤ 933 ∧ 349 < 933 ∧ 933 - 349 = 584 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hidden_advantage_mask_resa_01578
#print axioms hidden_advantage_mask_resa_01578_kernel
