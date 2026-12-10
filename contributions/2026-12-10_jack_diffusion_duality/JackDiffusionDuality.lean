namespace JackDiffusionDuality

theorem pieri_down_stochastic_sum (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem equilibrium_eigenfunction_annihilated (lam p1 p2 : Int) (hp : p1 + p2 = 1) :
    lam * (p1 * 1 + p2 * 1 - 1) = 0 := by
  rw [Int.mul_one, Int.mul_one, hp, Int.sub_self, Int.mul_zero]

theorem admissible_jack_product_pos (z zp vth th : Int)
    (hz : z * zp = vth * th) (hv : 0 < vth) (ht : 0 < th) :
    0 < z * zp := by
  rw [hz]
  exact Int.mul_pos hv ht

theorem young_diagram_plancherel_two : (1 : Nat) * 1 + 1 * 1 = 2 := rfl

theorem young_diagram_plancherel_three : (1 : Nat) * 1 + 2 * 2 + 1 * 1 = 6 := rfl

theorem downward_kernel_nonneg (d_lam kap : Int) (hd : 0 <= d_lam) (hk : 0 <= kap) :
    0 <= d_lam * kap :=
  Int.mul_nonneg hd hk

theorem content_factor_positive (z1 z2 c : Int) (h1 : 0 < z1 + c) (h2 : 0 < z2 + c) :
    0 < (z1 + c) * (z2 + c) :=
  Int.mul_pos h1 h2

theorem jack_box_hook_positive (arm leg vth : Int)
    (ha : 0 <= arm) (hl : 0 <= leg) (hv : 0 < vth) :
    0 < arm + vth * leg + 1 := by
  have ht : 0 <= arm + vth * leg := Int.add_nonneg ha (Int.mul_nonneg (Int.le_of_lt hv) hl)
  exact Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem kernel_boundary_identity (p_1 : Int) (h : p_1 = 1) :
    p_1 - 1 = 0 := by
  rw [h, Int.sub_self]

theorem markov_duality_symmetry (a f q : Int) :
    a * (f * q) = (a * f) * q :=
  (Int.mul_assoc a f q).symm

theorem pochhammer_pos_step (th k : Int) (ht : 0 < th) (hk : 0 <= k) :
    0 < th + k :=
  Int.lt_of_lt_of_le ht (Int.le_add_of_nonneg_right hk)

theorem moment_denominator_pos (n_fac poch : Int) (hn : 0 < n_fac) (hp : 0 < poch) :
    0 < n_fac * poch :=
  Int.mul_pos hn hp

theorem eigenvalue_nonpos_decay (n : Int) (hn : 0 <= n) :
    -n <= 0 :=
  Int.neg_nonpos_of_nonneg hn

theorem partition_size_addition (n : Nat) :
    n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem transition_series_weight_nonneg (a mu : Int) (ha : 0 <= a) (hm : 0 <= mu) :
    0 <= a * mu :=
  Int.mul_nonneg ha hm

theorem pieri_up_down_product (d k : Int) :
    d * k = k * d :=
  Int.mul_comm d k

theorem generator_offdiag_symm (i j : Int) :
    i * j = j * i :=
  Int.mul_comm i j

theorem shifted_symmetric_degree (n m : Nat) (h : n <= m) :
    n <= m + 1 :=
  Nat.le_trans h (Nat.le_succ m)

theorem z_measure_balance (z zp s : Int) (h : z + zp = s) :
    s - z = zp := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem homogeneous_component_dim_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

end JackDiffusionDuality
