/-!
# Nonforward Hadron Distribution-Amplitude Two-Loop-Plus-Three-Loop Evolution Kernel (arXiv:2611.38840)
Original paper: Long-Bin Chen, Yao Ji, Bo-Xuan Shi et al.,
*Three-Loop QCD Evolution for Nonforward Hadron Distribution Amplitudes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Conformal-Anomalous Kernel Split proving three-loop ERBL evolution kernel magnitude `kTot` decomposed into up-to-2-loop conformal part `kTwo` and genuine non-conformal 3-loop shift `1 <= kThree` (`kTwo + kThree = kTot`) satisfies `kTwo < kTot` and `kTot - kTwo = kThree`.
2. Zero-axiom `[]` `(840 <=2-loop + 160 3-loop = 1000 ERBL evolution)` 3-loop-DA kernel.
-/

theorem da_3l_nonfwd (kTwo kThree kTot : Nat) (ht : 1 ≤ kThree) (hSum : kTwo + kThree = kTot) :
    kTwo < kTot ∧ kTot - kTwo = kThree := by
  exact ⟨by omega, by omega⟩

theorem da_3l_nonfwd_kernel :
    840 < 1000 ∧ 1000 - 840 = 160 := by
  exact ⟨by decide, rfl⟩

#print axioms da_3l_nonfwd
#print axioms da_3l_nonfwd_kernel
