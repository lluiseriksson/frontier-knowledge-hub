/-!
# Meta-IMSC Implicitly Masked OFDM Subcarrier Bandwidth Savings (arXiv:2612.05952)
Original paper: Mingtong Zhang, Haixia Zhang, Dongfeng Yuan,
*Meta-IMSC: Implicit Masking-enhanced Fast-adaptation OFDM Semantic Communication System with Meta-learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OFDM Masked-Subcarrier Savings proving transmitting `kAct < nSub` active semantic subcarriers over `T >= 1` OFDM symbols strictly reduces resource-element usage `T * kAct < T * nSub` by exact `T * (nSub - kAct)`:
2. Zero-axiom `[]` `(14 * 32 + 14 * 32 = 14 * 64)` Meta-IMSC kernel.
-/

theorem meta_imsc_ofdm (T kAct nSub : Nat) (hT : 1 ≤ T) (hK : kAct < nSub) :
    T * kAct < T * nSub ∧ T * kAct + T * (nSub - kAct) = T * nSub := by
  have h1 : T * kAct < T * nSub := Nat.mul_lt_mul_of_pos_left hK (by omega)
  have h2 : T * kAct + T * (nSub - kAct) = T * nSub := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem meta_imsc_ofdm_kernel : 14 * 32 < 14 * 64 ∧ 14 * 32 + 14 * (64 - 32) = 14 * 64 := by
  exact ⟨by decide, rfl⟩

#print axioms meta_imsc_ofdm
#print axioms meta_imsc_ofdm_kernel
