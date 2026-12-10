-- Constructive Init-only formalization for arXiv:2612.09846 (Extremal Sigma-Irregularity)

namespace ExtremalSigmaIrreg

def sigmaAli (n c : Int) : Int :=
  (n - 1) * ((n - 2) * (n - 2)) - 2 * c * (2 * n - 5) + c * c * (c - 1)

theorem sigmaAli_star (n : Int) :
    sigmaAli n 0 = (n - 1) * ((n - 2) * (n - 2)) := by
  dsimp [sigmaAli]
  simp only [Int.zero_mul, Int.sub_zero, Int.add_zero]

theorem sigmaAli_unicyclic (n : Int) :
    sigmaAli n 1 = (n - 1) * ((n - 2) * (n - 2)) - 2 * (2 * n - 5) := by
  dsimp [sigmaAli]
  exact Int.add_zero _

theorem sigmaAli_n5_c0 : sigmaAli 5 0 = 36 := by decide

theorem sigmaAli_n5_c1 : sigmaAli 5 1 = 26 := by decide

theorem sigmaAli_n5_c2 : sigmaAli 5 2 = 20 := by decide

theorem m1_disjoint_pairs (d2sum r p : Int) (h : d2sum - 2 * r + 2 * p = r * (r - 1)) :
    d2sum = r * (r + 1) - 2 * p := by
  have hr : r * (r - 1) + 2 * r = r * (r + 1) := by
    rw [Int.mul_sub, Int.mul_one, Int.mul_add, Int.mul_one]
    have h2 : 2 * r = r + r := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul]
    rw [h2, Int.sub_eq_add_neg]
    refine Eq.trans (b := r * r + r + (r + -r)) ?_ ?_
    · ac_rfl
    · rw [Int.add_right_neg, Int.add_zero]
  have hd : d2sum = (d2sum - 2 * r + 2 * p) + 2 * r - 2 * p := by
    simp only [Int.sub_eq_add_neg]
    refine Eq.trans (b := d2sum + (-(2 * r) + 2 * r) + (2 * p + -(2 * p))) ?_ ?_
    · rw [Int.add_left_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    · ac_rfl
  rw [hd, h, hr]

theorem kelmans_m1_gain (du dv y : Int) :
    (du + y) * (du + y) + (dv - y) * (dv - y) - (du * du + dv * dv) =
      2 * y * (du - dv + y) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c1 : du * y = y * du := Int.mul_comm du y
  have c2 : dv * y = y * dv := Int.mul_comm dv y
  have c3 : 2 * y * du = y * du + y * du := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 y du, h2, Int.add_mul, Int.one_mul]
  have c4 : 2 * y * dv = y * dv + y * dv := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 y dv, h2, Int.add_mul, Int.one_mul]
  have c5 : 2 * y * y = y * y + y * y := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 y y, h2, Int.add_mul, Int.one_mul]
  rw [c1, c2, c3, c4, c5]
  refine Eq.trans (b := (y * du + -(y * dv) + y * y + (y * du + -(y * dv) + y * y)) +
      ((du * du + -(du * du)) + (dv * dv + -(dv * dv)))) ?_ ?_
  · ac_rfl
  · simp only [Int.add_right_neg, Int.add_zero, Int.neg_add]
    ac_rfl

theorem star_edges_le_n_sq (n : Nat) (hn : 1 <= n) :
    n - 1 <= n * (n - 1) := Nat.le_mul_of_pos_left (n - 1) hn

theorem star_sigma_nonneg (n : Int) (hn : 2 <= n) :
    0 <= (n - 1) * ((n - 2) * (n - 2)) := by
  have h1 : 0 <= n - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) hn)
  have h2 : 0 <= n - 2 := Int.sub_nonneg.mpr hn
  exact Int.mul_nonneg h1 (Int.mul_nonneg h2 h2)

theorem w_cell_diff_j_sample : (2 : Int) * (20 + 0 - 6 - 2) = 24 := by decide

theorem w_cell_diff_l_sample : (4 : Int) * (10 - 2 + 2 - 0) = 40 := by decide

theorem sigma_edge_sq_nonneg (du dv : Int) : 0 <= (du - dv) * (du - dv) := by
  cases (du - dv) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem sigma_edge_symm (du dv : Int) : (du - dv) * (du - dv) = (dv - du) * (dv - du) := by
  have hneg : du - dv = -(dv - du) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hneg, Int.neg_mul_neg]

theorem cyclomatic_edges_relation (n c : Nat) (h : 1 <= n) : n - 1 + c + 1 = n + c := by
  have hs : n - 1 + 1 = n := Nat.sub_add_cancel h
  rw [Nat.add_assoc, Nat.add_comm c 1, ← Nat.add_assoc, hs]

theorem bipartite_free_k2_max (n : Nat) : n * (n - 1) <= n * n :=
  Nat.mul_le_mul_left n (Nat.sub_le n 1)

theorem zagreb_sum_pos (r : Nat) (hr : 1 <= r) : 2 <= r * (r + 1) := by
  have h1 : 1 * 2 <= r * (r + 1) := Nat.mul_le_mul hr (Nat.add_le_add_right hr 1)
  exact h1

theorem f_alpha_mono (sig m1 a1 a2 : Int) (hm : 0 <= m1) (ha : a1 <= a2) :
    sig + a1 * m1 <= sig + a2 * m1 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha hm) sig

theorem ali_c_upper (n c : Nat) (h : c <= n - 2) : c <= n :=
  Nat.le_trans h (Nat.sub_le n 2)

theorem universal_deg_shift (n : Nat) (h : 1 <= n) : n - 1 < n :=
  Nat.sub_lt h (by decide)

theorem sum_deg_twice_edges (m : Nat) : m + m = 2 * m := by
  have c2 : (2 : Nat) = 1 + 1 := rfl
  rw [c2, Nat.add_mul, Nat.one_mul]

#print axioms sigmaAli_star
#print axioms m1_disjoint_pairs
#print axioms kelmans_m1_gain

end ExtremalSigmaIrreg
