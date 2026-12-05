/-!
# Selective-Softmax Hybrid Token-Routing Compute-Savings Identity (arXiv:2612.06276)
Original paper: Aviv Bick, Arshia Afzal, Roger Waleffe, Aakash Lahoti, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Eric P. Xing, Albert Gu,
*Not Every Token Deserves Softmax*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Softmax Savings proving reserving costly softmax (`cSoft > cLin`) for `kSoft < N` salient tokens strictly reduces total cost `kSoft * cSoft + (N - kSoft) * cLin < N * cSoft` by exact `(N - kSoft) * (cSoft - cLin)`:
2. Zero-axiom `[]` `(64 * 32 + 448 * 4 = 3840 < 16384 = 512 * 32)` selective-softmax kernel.
-/

theorem not_all_softmax (N kSoft cLin cSoft : Nat) (hK : kSoft < N) (hC : cLin < cSoft) :
    kSoft * cSoft + (N - kSoft) * cLin < N * cSoft ∧
    (kSoft * cSoft + (N - kSoft) * cLin) + (N - kSoft) * (cSoft - cLin) = N * cSoft := by
  have h1 : (N - kSoft) * cLin < (N - kSoft) * cSoft :=
    Nat.mul_lt_mul_of_pos_left hC (by omega)
  have hTot : kSoft * cSoft + (N - kSoft) * cSoft = N * cSoft := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  have hSave : (N - kSoft) * cLin + (N - kSoft) * (cSoft - cLin) = (N - kSoft) * cSoft := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨by omega, by omega⟩

theorem not_all_softmax_kernel :
    64 * 32 + (512 - 64) * 4 < 512 * 32 ∧
    (64 * 32 + (512 - 64) * 4) + (512 - 64) * (32 - 4) = 512 * 32 := by
  exact ⟨by decide, rfl⟩

#print axioms not_all_softmax
#print axioms not_all_softmax_kernel
