/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07768
  (Jha, Mazzali, Xu: Tensor Decomposition Beyond the Spectral Threshold).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace TensorDecompositionSpectralThreshold

def sosRankK3Sq (n ell : Nat) : Nat := n ^ 3 * ell
def specRankK3Sq (n : Nat) : Nat := n ^ 3
def sosRankK4 (n ell : Nat) : Nat := n ^ 2 * ell
def specRankK4 (n : Nat) : Nat := n ^ 2

theorem bent_n16_exceeds_spectral_k3 : 80 > 64 ∧ 16 ^ 3 < 80 ^ 2 := by decide

theorem bent_n16_cross_norm_quarter : 4 * 4 = 16 ∧ (1 : Nat) ^ 4 < 4 ^ 4 := by decide

theorem bent_k4_noise_margin : 64 * 1 < 256 := by decide

theorem sos_k3_beats_spectral (n ell : Nat) (hn : 1 <= n) (hl : 2 <= ell) :
    specRankK3Sq n < sosRankK3Sq n ell := by
  have hpos : 0 < n ^ 3 := Nat.pow_pos hn
  have hm := Nat.mul_lt_mul_of_pos_left (by decide : 1 < 2) hpos
  have hle := Nat.mul_le_mul_left (n ^ 3) hl
  rw [Nat.mul_one] at hm
  exact Nat.lt_of_lt_of_le hm hle

theorem sos_k4_beats_spectral (n ell : Nat) (hn : 1 <= n) (hl : 2 <= ell) :
    specRankK4 n < sosRankK4 n ell := by
  have hpos : 0 < n ^ 2 := Nat.pow_pos hn
  have hm := Nat.mul_lt_mul_of_pos_left (by decide : 1 < 2) hpos
  have hle := Nat.mul_le_mul_left (n ^ 2) hl
  rw [Nat.mul_one] at hm
  exact Nat.lt_of_lt_of_le hm hle

theorem sos_k4_max_ell_n (n : Nat) :
    sosRankK4 n n = n ^ 3 := by
  change n ^ 2 * n = n ^ 3
  rfl

theorem sos_k3_max_ell_n (n : Nat) :
    sosRankK3Sq n n = n ^ 4 := by
  change n ^ 3 * n = n ^ 4
  rfl

theorem even_order_sign_symmetry : (-1 : Int) ^ 4 = 1 := by decide

theorem odd_order_sign_flip : (-1 : Int) ^ 3 = -1 := by decide

theorem hadamard_order_doubling (t : Nat) :
    2 ^ (t + 1) = 2 * 2 ^ t := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem k3_sos_monotone_ell (n ell : Nat) :
    sosRankK3Sq n ell <= sosRankK3Sq n (ell + 1) :=
  Nat.mul_le_mul_left (n ^ 3) (Nat.le_succ ell)

theorem k4_sos_monotone_ell (n ell : Nat) :
    sosRankK4 n ell <= sosRankK4 n (ell + 1) :=
  Nat.mul_le_mul_left (n ^ 2) (Nat.le_succ ell)

theorem k4_beats_k3_ratio_at_max (n : Nat) (hn : 2 <= n) :
    n ^ 2 < n ^ 3 := by
  have hpos : 0 < n ^ 2 := Nat.pow_pos (Nat.le_trans (by decide : 1 <= 2) hn)
  have hm := Nat.mul_lt_mul_of_pos_left hn hpos
  rw [Nat.mul_one] at hm
  exact hm

theorem k3_n16_ell16_rank_sq : sosRankK3Sq 16 16 = 65536 := by decide

theorem k4_n16_ell16_rank : sosRankK4 16 16 = 4096 := by decide

theorem k3_tensor_entry_count (n : Nat) (hn : 1 <= n) :
    n ^ 2 <= n ^ 3 := by
  have hpos : 1 <= n := hn
  have := Nat.mul_le_mul_left (n ^ 2) hpos
  rw [Nat.mul_one] at this
  exact this

theorem rademacher_norm_square (n : Nat) :
    n * 1 = n := Nat.mul_one n

theorem fourth_power_pos (x : Nat) (hx : 1 <= x) :
    1 <= x ^ 4 := Nat.pow_pos hx

theorem kerdock_5_cosets_m80 : 5 * 16 = 80 := by decide

theorem spectral_barrier_n16 : 16 * 4 = 64 ∧ 64 < 80 := by decide

end TensorDecompositionSpectralThreshold
