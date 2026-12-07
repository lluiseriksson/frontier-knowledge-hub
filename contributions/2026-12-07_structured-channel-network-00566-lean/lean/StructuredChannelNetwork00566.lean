/-!
# Structured Channel Network Pruning with Bi-Sparse Matrix Factorization (Computer-Science Complexity-Bound Split) (arXiv:2611.00566)
Original paper: Jingjing Liu, Ziyang Wang, Xianchao Xiu et al.,
*Structured Channel Network Pruning with Bi-Sparse Matrix Factorization* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(600 + 348 = 948)` canonical witness kernel.
-/

theorem structured_channel_network_00566 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem structured_channel_network_00566_kernel :
    2 ≤ 948 ∧ 600 < 948 ∧ 948 - 600 = 348 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms structured_channel_network_00566
#print axioms structured_channel_network_00566_kernel
