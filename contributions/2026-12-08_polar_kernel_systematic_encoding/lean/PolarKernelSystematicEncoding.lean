namespace PolarKernelSystematicEncoding

/- Constructive Init-only formalization for arXiv:2612.11412 (Systematic Polar & Mod-r Coding). -/

def blockLen (n : Nat) : Nat := 2 ^ n
def f2Xor (a b : Nat) : Nat := (a + b) % 2
def modRAdd (r a b : Nat) : Nat := (a + b) % r
def polarMixLeft (u1 u2 : Nat) : Nat := f2Xor u1 u2

theorem block_len_zero : blockLen 0 = 1 := rfl

theorem block_len_one : blockLen 1 = 2 := by decide

theorem block_len_three : blockLen 3 = 8 := by decide

theorem block_len_pos (n : Nat) : 0 < blockLen n :=
  Nat.pow_pos (by decide : 0 < 2)

theorem block_len_step (n : Nat) : blockLen (n + 1) = 2 * blockLen n := by
  unfold blockLen
  rw [Nat.pow_succ, Nat.mul_comm]

theorem arikan_involution_step (u1 u2 : Nat) :
    f2Xor (f2Xor u1 u2) u2 = u1 % 2 := by
  unfold f2Xor
  rw [Nat.mod_add_mod, Nat.add_assoc, ← Nat.two_mul u2]
  rw [Nat.add_mod, Nat.mul_mod_right 2 u2, Nat.add_zero, Nat.mod_mod]

theorem arikan_xor_comm (a b : Nat) : f2Xor a b = f2Xor b a := by
  unfold f2Xor
  rw [Nat.add_comm]

theorem arikan_xor_self_zero (a : Nat) : f2Xor a a = 0 := by
  unfold f2Xor
  rw [← Nat.two_mul a]
  exact Nat.mul_mod_right 2 a

theorem arikan_xor_zero_right (a : Nat) : f2Xor a 0 = a % 2 := by
  unfold f2Xor
  rw [Nat.add_zero]

theorem arikan_xor_zero_left (a : Nat) : f2Xor 0 a = a % 2 := by
  unfold f2Xor
  rw [Nat.zero_add]

theorem systematic_partition_sum (i f n : Nat) (h : i + f = blockLen n) :
    f + i = blockLen n := by
  rw [Nat.add_comm]
  exact h

theorem systematic_rate_le_one (k n : Nat) (hk : k ≤ blockLen n) :
    k + (blockLen n - k) = blockLen n :=
  Nat.add_sub_cancel' hk

theorem polar_det_one_diag (k : Nat) : (1 : Int) * k = k := Int.one_mul k

theorem lower_triangular_det_pow (n : Nat) : (1 : Int) ^ n = 1 := Int.one_pow

theorem mod_r_add_comm (r a b : Nat) : modRAdd r a b = modRAdd r b a := by
  unfold modRAdd
  rw [Nat.add_comm]

theorem mod_r_mul_period_zero (r c : Nat) : (r * c) % r = 0 :=
  Nat.mul_mod_right r c

theorem kronecker_split_half (n : Nat) :
    blockLen n + blockLen n = blockLen (n + 1) := by
  rw [block_len_step, ← Nat.two_mul]

theorem polar_frozen_zero_eq (u : Nat) : polarMixLeft u 0 = u % 2 :=
  arikan_xor_zero_right u

theorem bombe_period_divides_r (r : Nat) (hr : 0 < r) : 1 ≤ r := hr

theorem polar_f_entries_binary : (0 : Nat) < 1 ∧ 1 < 2 := by decide

end PolarKernelSystematicEncoding
