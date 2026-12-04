/-!
# Equal-Bit Recurrent-Module Message-Count vs Bit-Width Tradeoff (arXiv:2612.05825)
Original paper: Xuanyu Yang, Tong Guo,
*Fewer Messages or Coarser Messages? An Equal-Bit Comparison Between Recurrent Modules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Equal-Bit Inverse Tradeoff proving under matched communication budget `m1 * b1 = m2 * b2` with coarser precision `b1 < b2` and `1 <= m2`, finer messages strictly reduce message count `m2 < m1`:
2. Zero-axiom `[]` `(16 * 4 = 8 * 8 = 64 bits -> 8 < 16)` equal-bit kernel.
-/

theorem equal_bit_rec (m1 b1 m2 b2 : Nat)
    (hM : 1 ≤ m2) (hB : b1 < b2) (hEq : m1 * b1 = m2 * b2) :
    m2 < m1 := by
  have h1 : m2 * b1 < m2 * b2 := Nat.mul_lt_mul_of_pos_left hB (by omega)
  rw [← hEq] at h1
  match Nat.lt_or_ge m2 m1 with
  | Or.inl hLt => exact hLt
  | Or.inr hGe =>
    have h2 : m1 * b1 ≤ m2 * b1 := Nat.mul_le_mul_right b1 hGe
    omega

theorem equal_bit_rec_kernel : 16 * 4 = 8 * 8 ∧ 8 < 16 := by
  exact ⟨rfl, by decide⟩

#print axioms equal_bit_rec
#print axioms equal_bit_rec_kernel
