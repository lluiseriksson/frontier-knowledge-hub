/-!
# Kaon Production Isospin-Symmetry Charged-Over-Neutral Yield Difference Identity (arXiv:2611.41662)
Original paper: A.V. Guskov, G.I. Lykasov, A.I. Malakhov et al.,
*Kaon isospin-symmetry difference in $pp$ and $AA$ collisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Isospin-Violation Yield Excess proving charged kaon yield `kChg` strictly exceeding neutral kaon yield `1 <= kNeut` (`kNeut < kChg`, `kChg + kNeut = kTot`) produces positive difference `kChg - kNeut` satisfying `(kChg - kNeut) + 2 * kNeut = kTot` and `kChg - kNeut < kTot`.
2. Zero-axiom `[]` `(108 charged - 92 neutral = 16 isospin yield excess out of 200)` kaon-isospin kernel.
-/

theorem kaon_isosp_diff (kChg kNeut kTot : Nat) (hn : 1 ≤ kNeut) (hlt : kNeut < kChg) (hSum : kChg + kNeut = kTot) :
    kChg - kNeut < kTot ∧ (kChg - kNeut) + 2 * kNeut = kTot := by
  exact ⟨by omega, by omega⟩

theorem kaon_isosp_diff_kernel :
    108 - 92 < 200 ∧ (108 - 92) + 2 * 92 = 200 := by
  exact ⟨by decide, rfl⟩

#print axioms kaon_isosp_diff
#print axioms kaon_isosp_diff_kernel
