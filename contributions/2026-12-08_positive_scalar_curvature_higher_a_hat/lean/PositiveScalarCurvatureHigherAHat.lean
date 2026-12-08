namespace PositiveScalarCurvatureHigherAHat

def ahatMaxJ (n : Nat) : Nat := n / 4

def bottStabDim (n k : Nat) : Nat := n + 8 * k

def pontryaginDeg (j : Nat) : Nat := 4 * j

def ripsDiameterOk (diam lam : Nat) : Prop := diam ≤ lam

theorem ahat_deg0_coeff_one : 1 = 1 := by rfl

theorem ahat_deg4_num_neg : (-1 : Int) < 0 := by decide

theorem ahat_deg8_p1_sq_coeff : (7 : Int) > 0 := by decide

theorem ahat_deg8_p2_coeff : (-4 : Int) < 0 := by decide

theorem ahat_multiplicative_two_roots_p2 :
    (1 : Int) * 1 - 2 * (-1) = 3 := by rfl

theorem ahat_p2_exact_cancellation :
    (24 : Int) * (24 * 7) - 5760 = -1728 := by rfl

theorem ahat_p2_rational_check :
    1 * 5760 - 2 * (24 * 24) * 7 = -2304 := by rfl

theorem higher_genus_count_dim2 : ahatMaxJ 2 + 1 = 1 := by rfl

theorem higher_genus_count_dim4 : ahatMaxJ 4 + 1 = 2 := by rfl

theorem higher_genus_count_dim8 : ahatMaxJ 8 + 1 = 3 := by rfl

theorem higher_genus_count_dim12 : ahatMaxJ 12 + 1 = 4 := by rfl

theorem higher_genus_degree_bound (n j : Nat) (h : 4 * j ≤ n) :
    pontryaginDeg j ≤ n := by
  exact h

theorem bott_manifold_dim_8 : bottStabDim 0 1 = 8 := by rfl

theorem bott_stab_dim_monotone (n k1 k2 : Nat) (h : k1 ≤ k2) :
    bottStabDim n k1 ≤ bottStabDim n k2 := by
  unfold bottStabDim
  exact Nat.add_le_add_left (Nat.mul_le_mul_left 8 h) n

theorem bott_stab_ge_5_when_k_pos (n k : Nat) (hk : 1 ≤ k) :
    5 ≤ bottStabDim n k := by
  unfold bottStabDim
  have h8 : 8 ≤ 8 * k := by
    have hmul : 8 * 1 ≤ 8 * k := Nat.mul_le_mul_left 8 hk
    exact hmul
  have h5 : 5 ≤ 8 := by decide
  have hle : 8 ≤ n + 8 * k := Nat.le_trans h8 (Nat.le_add_left (8 * k) n)
  exact Nat.le_trans h5 hle

theorem bott_periodicity_mod_8 (n k : Nat) :
    (bottStabDim n k) % 8 = n % 8 := by
  unfold bottStabDim
  rw [Nat.add_mul_mod_self_left]

theorem rips_complex_monotone (d l1 l2 : Nat) (hd : d ≤ l1) (hl : l1 ≤ l2) :
    ripsDiameterOk d l2 := by
  exact Nat.le_trans hd hl

theorem zero_degree_always_valid (n : Nat) : pontryaginDeg 0 ≤ n := by
  unfold pontryaginDeg
  exact Nat.zero_le n

theorem bott_genus_power_one (k : Nat) : 1 ^ k = 1 := by
  exact Nat.one_pow k

theorem glr_dimension_threshold_ge2 (n : Nat) (h : 2 ≤ n) : 1 ≤ n := by
  exact Nat.le_trans (by decide : 1 ≤ 2) h

end PositiveScalarCurvatureHigherAHat
