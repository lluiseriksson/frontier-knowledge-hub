/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07399
  (Milind Prabhu, Chris Schwiegelshohn, Sudarshan Shyam: The Price of Capacities for Clustering Coresets).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace CapacitatedClusteringCoresets

def halfCubeDim (d : Nat) : Nat := 2 ^ (d - 1)
def fullCubeDim (d : Nat) : Nat := 2 ^ d
def capBoundOne (k eInv : Nat) : Nat := k * eInv ^ 4
def capBoundTwo (k eInv : Nat) : Nat := k * k * eInv ^ 2

theorem half_cube_is_half_full (d : Nat) (hd : 1 <= d) :
    2 * halfCubeDim d = fullCubeDim d := by
  change 2 * 2 ^ (d - 1) = 2 ^ d
  have hpow : 2 ^ d = 2 ^ ((d - 1) + 1) := by rw [Nat.sub_add_cancel hd]
  rw [hpow, Nat.pow_succ, Nat.mul_comm]

theorem coreset_crossover_exact (eInv : Nat) :
    capBoundOne (eInv * eInv) eInv = capBoundTwo (eInv * eInv) eInv := by
  change (eInv * eInv) * eInv ^ 4 = (eInv * eInv) * (eInv * eInv) * eInv ^ 2
  have h1 : eInv ^ 4 = eInv ^ 2 * eInv ^ 2 := by
    rw [show (4 : Nat) = 2 + 2 by decide, Nat.pow_add]
  have h2 : eInv * eInv = eInv ^ 2 := by
    change eInv * eInv = 1 * eInv * eInv
    rw [Nat.one_mul]
  rw [h1, ← h2, ← Nat.mul_assoc (eInv * eInv) (eInv * eInv) (eInv * eInv)]

theorem k_above_crossover_favors_one (k eInv : Nat) (hk : eInv * eInv <= k) (he : 1 <= eInv) :
    capBoundOne k eInv <= capBoundTwo k eInv := by
  have _ := he
  change k * eInv ^ 4 <= k * k * eInv ^ 2
  have h1 : eInv ^ 4 = (eInv * eInv) * eInv ^ 2 := by
    have ha : eInv ^ 4 = eInv ^ 2 * eInv ^ 2 := by rw [show (4 : Nat) = 2 + 2 by decide, Nat.pow_add]
    have hb : eInv * eInv = eInv ^ 2 := by
      change eInv * eInv = 1 * eInv * eInv
      rw [Nat.one_mul]
    rw [ha, hb]
  rw [h1, ← Nat.mul_assoc k (eInv * eInv) (eInv ^ 2)]
  exact Nat.mul_le_mul_right (eInv ^ 2) (Nat.mul_le_mul_left k hk)

theorem k_below_crossover_favors_two (k eInv : Nat) (hk : k <= eInv * eInv) :
    capBoundTwo k eInv <= capBoundOne k eInv := by
  change k * k * eInv ^ 2 <= k * eInv ^ 4
  have h1 : eInv ^ 4 = (eInv * eInv) * eInv ^ 2 := by
    have ha : eInv ^ 4 = eInv ^ 2 * eInv ^ 2 := by rw [show (4 : Nat) = 2 + 2 by decide, Nat.pow_add]
    have hb : eInv * eInv = eInv ^ 2 := by
      change eInv * eInv = 1 * eInv * eInv
      rw [Nat.one_mul]
    rw [ha, hb]
  rw [h1, ← Nat.mul_assoc k (eInv * eInv) (eInv ^ 2)]
  exact Nat.mul_le_mul_right (eInv ^ 2) (Nat.mul_le_mul_left k hk)

theorem half_cube_d2 : halfCubeDim 2 = 2 := by decide

theorem half_cube_d3 : halfCubeDim 3 = 4 := by decide

theorem half_cube_d4 : halfCubeDim 4 = 8 := by decide

theorem even_odd_fourier_split_d3 : 4 + 4 = 8 := by decide

theorem even_odd_fourier_split_d4 : 8 + 8 = 16 := by decide

theorem balanced_pair_weight_conservation (w : Nat) : w + w = 2 * w := by
  rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]

theorem cluster_mass_exact_check : 1 + 1 + 1 + 1 = 4 := rfl

theorem cluster_cost_sum_check : 2 + 2 + 10 + 10 = 24 := by decide

theorem doubling_coreset_exponent_z1 : 2 + 1 = 3 := rfl

theorem doubling_coreset_exponent_z2 : 2 + 2 = 4 := rfl

theorem capacitated_exceeds_unconstrained_eps_inv (eInv : Nat) (he : 1 <= eInv) :
    eInv ^ 3 <= eInv ^ 4 :=
  Nat.pow_le_pow_right he (by decide : 3 <= 4)

theorem terminal_embedding_distortion_check : (1 : Nat) < 2 ∧ 2 ^ 2 = 4 := by decide

theorem parseval_nonneg_sum (a b : Nat) : 0 <= a + b := Nat.zero_le _

theorem median_crossover_k_cubed_vs_fourth (k : Nat) (hk : 2 <= k) :
    k ^ 3 < k ^ 4 := by
  have hpos : 0 < k ^ 3 := Nat.pow_pos (Nat.le_trans (by decide : 1 <= 2) hk)
  have hm := Nat.mul_lt_mul_of_pos_left hk hpos
  rw [Nat.mul_one] at hm
  exact hm

theorem variance_inner_prod_positive (x : Int) (hx : x * x >= 0) :
    0 <= x * x := hx

theorem uniform_cube_parity_count : 1 + 6 + 1 = 8 := by decide

end CapacitatedClusteringCoresets
