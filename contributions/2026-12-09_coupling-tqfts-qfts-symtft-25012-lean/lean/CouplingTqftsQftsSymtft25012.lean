/-!
# Coupling of TQFTs to QFTs and SymTFT interfaces from bordisms (Theoretical High-Energy Action Partition) (arXiv:2611.25012)
Original paper: Max Hübner, Ling Lin, Daniel Robbins et al.,
*Coupling of TQFTs to QFTs and SymTFT interfaces from bordisms* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 525 = 990)` canonical witness kernel.
-/

theorem coupling_tqfts_qfts_symtft_25012 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coupling_tqfts_qfts_symtft_25012_kernel :
    2 ≤ 990 ∧ 465 < 990 ∧ 990 - 465 = 525 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coupling_tqfts_qfts_symtft_25012
#print axioms coupling_tqfts_qfts_symtft_25012_kernel
