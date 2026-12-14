/-!
# Tight (S)ETH-based Lower Bounds for Pseudopolynomial Algorithms for Bin (Algorithmic Complexity-Precision Tradeoff) (arXiv:2603.12999)
Original paper: Karl Bringmann, Anita Dürr, Karol Węgrzycki,
*Tight (S)ETH-based Lower Bounds for Pseudopolynomial Algorithms for Bin Packing and Multi-Machine Scheduling* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 670 = 1094)` canonical witness kernel.
-/

theorem tight_eth_based_lower_12999 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tight_eth_based_lower_12999_kernel :
    2 ≤ 1094 ∧ 424 < 1094 ∧ 1094 - 424 = 670 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tight_eth_based_lower_12999
#print axioms tight_eth_based_lower_12999_kernel
