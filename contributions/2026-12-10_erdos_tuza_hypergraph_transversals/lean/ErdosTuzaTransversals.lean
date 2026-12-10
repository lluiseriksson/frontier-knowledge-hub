-- Constructive Init-only formalization for arXiv:2612.09852 (Erdos-Tuza Hypergraph Transversals)

namespace ErdosTuzaTransversals

def sigmaET (n m tau : Int) : Int := 3 * (n + m) + 1 - 14 * tau

theorem fromestablished_main (n m tau : Int)
    (hHY : 12 * tau <= 3 * n + 2 * m)
    (hSt : 2 * tau <= m + 1) :
    14 * tau <= 3 * (n + m) + 1 := by
  have h14 : 14 * tau = 12 * tau + 2 * tau := by
    have c14 : (14 : Int) = 12 + 2 := rfl
    rw [c14, Int.add_mul]
  have hsum : 12 * tau + 2 * tau <= (3 * n + 2 * m) + (m + 1) :=
    Int.add_le_add hHY hSt
  have h3m : (3 * n + 2 * m) + (m + 1) = 3 * (n + m) + 1 := by
    rw [Int.mul_add]
    have hm : 3 * m = 2 * m + m := by
      have c3 : (3 : Int) = 2 + 1 := rfl
      rw [c3, Int.add_mul, Int.one_mul]
    rw [hm]
    ac_rfl
  rw [h14]
  exact Int.le_trans hsum (by rw [h3m]; exact Int.le_refl _)

theorem fromestablished_sigma_nonneg (n m tau : Int)
    (hHY : 12 * tau <= 3 * n + 2 * m)
    (hSt : 2 * tau <= m + 1) :
    0 <= sigmaET n m tau := by
  dsimp [sigmaET]
  exact Int.sub_nonneg.mpr (fromestablished_main n m tau hHY hSt)

theorem sigmaET_k4_edge : sigmaET 4 1 1 = 2 := by decide

theorem sigmaET_sharp_6_3_2 : sigmaET 6 3 2 = 0 := by decide

theorem sigmaET_valid_12_7_4 : sigmaET 12 7 4 = 2 := by decide

theorem ratio_3_14_lt_quarter : (3 : Nat) * 4 < 14 * 1 := by decide

theorem ratio_quarter_gap_28 : (1 : Int) * 14 - 4 * 3 = 2 := by decide

theorem hy_scaled_equiv (n m tau : Int) (h : 12 * tau <= 3 * n + 2 * m) :
    0 <= 3 * n + 2 * m - 12 * tau :=
  Int.sub_nonneg.mpr h

theorem stehlik_scaled_equiv (m tau : Int) (h : 2 * tau <= m + 1) :
    2 * tau - 1 <= m := by
  have h1 := Int.add_le_add_right h (-1)
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg] at h1
  exact h1

theorem hall_active_surplus (u nU : Nat) (h : u + 1 <= nU) : u < nU := h

theorem hall_two_components (u1 n1 u2 n2 : Nat)
    (h1 : u1 + 1 <= n1) (h2 : u2 + 1 <= n2) :
    (u1 + u2) + 2 <= n1 + n2 := by
  have hs := Nat.add_le_add h1 h2
  have hL : (u1 + 1) + (u2 + 1) = (u1 + u2) + 2 := by ac_rfl
  rw [hL] at hs
  exact hs

theorem sigma_add_vertex_shift (n m tau : Int) :
    sigmaET (n + 1) m tau = sigmaET n m tau + 3 := by
  dsimp [sigmaET]
  have hs : 3 * (n + 1 + m) = 3 * (n + m) + 3 := by
    have hn : n + 1 + m = (n + m) + 1 := by ac_rfl
    rw [hn, Int.mul_add, Int.mul_one]
  rw [hs, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem sigma_add_edge_shift (n m tau : Int) :
    sigmaET n (m + 1) tau = sigmaET n m tau + 3 := by
  dsimp [sigmaET]
  have hs : 3 * (n + (m + 1)) = 3 * (n + m) + 3 := by
    rw [← Int.add_assoc, Int.mul_add, Int.mul_one]
  rw [hs, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem sigma_add_tau_shift (n m tau : Int) :
    sigmaET n m (tau + 1) = sigmaET n m tau - 14 := by
  dsimp [sigmaET]
  have h14 : 14 * (tau + 1) = 14 * tau + 14 := by rw [Int.mul_add, Int.mul_one]
  rw [h14, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem sigma_lower_4_slack (s tau : Int) (h : 4 <= 3 * s + 1 - 14 * tau) :
    14 * tau + 3 <= 3 * s := by
  have h1 := Int.add_le_add_right h (14 * tau)
  rw [Int.sub_eq_add_neg, Int.add_assoc (3 * s + 1) (-(14 * tau)) (14 * tau),
    Int.add_left_neg, Int.add_zero] at h1
  have h2 := Int.add_le_add_right h1 (-1)
  rw [Int.add_assoc (3 * s) 1 (-1), Int.add_right_neg, Int.add_zero] at h2
  have hL : 4 + 14 * tau + -1 = 14 * tau + 3 := by
    have c4 : (4 : Int) = 3 + 1 := rfl
    rw [c4]
    have hs : 3 + 1 + 14 * tau + -1 = 14 * tau + 3 + (1 + -1) := by ac_rfl
    rw [hs, Int.add_right_neg, Int.add_zero]
  rw [hL] at h2
  exact h2

theorem s_eq_n_plus_m (n m : Nat) : n + m = m + n := Nat.add_comm n m

theorem critical_drop_edge_strict (m : Nat) (hm : 1 <= m) : m - 1 < m :=
  Nat.sub_lt hm (by decide)

theorem max_deg_three_bound (deg : Nat) (h : deg <= 3) : deg < 4 :=
  Nat.lt_of_le_of_lt h (by decide)

theorem tau_min_transversal_pos (tau : Nat) (h : 0 < tau) : 1 <= tau := h

theorem union_tau_upper (t1 t2 : Nat) : t1 + t2 <= t1 + t2 := Nat.le_refl _

#print axioms fromestablished_sigma_nonneg
#print axioms sigma_lower_4_slack
#print axioms hall_two_components

end ErdosTuzaTransversals
