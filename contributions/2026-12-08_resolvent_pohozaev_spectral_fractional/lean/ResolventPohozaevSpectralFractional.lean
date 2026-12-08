namespace ResolventPohozaevSpectralFractional

def balakrishnanNum (lam _t : Int) : Int := lam

def balakrishnanDen (lam t : Int) : Int := lam + t

def pohozaevCriticalScaled (n s2 : Int) : Int := n - s2

def nearbyEpsDoubled (e : Int) : Int := 2 * e

theorem balakrishnan_den_pos (lam t : Int) (hl : 0 < lam) (ht : 0 ≤ t) :
    0 < balakrishnanDen lam t := by
  unfold balakrishnanDen
  exact Int.add_pos_of_pos_of_nonneg hl ht

theorem balakrishnan_num_le_den (lam t : Int) (ht : 0 ≤ t) :
    balakrishnanNum lam t ≤ balakrishnanDen lam t := by
  unfold balakrishnanNum balakrishnanDen
  exact Int.le_add_of_nonneg_right ht

theorem balakrishnan_monotone_cross (l1 l2 t : Int) (h : l1 ≤ l2) (ht : 0 ≤ t) :
    l1 * (l2 + t) ≤ l2 * (l1 + t) := by
  rw [Int.mul_add, Int.mul_add, Int.mul_comm l1 l2]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h ht) (l2 * l1)

theorem pohozaev_weight_n2_s_half : pohozaevCriticalScaled 2 1 = 1 := by rfl

theorem pohozaev_weight_n3_s_half : pohozaevCriticalScaled 3 1 = 2 := by rfl

theorem pohozaev_weight_n4_s_1 : pohozaevCriticalScaled 4 2 = 2 := by rfl

theorem pohozaev_critical_pos (n s2 : Int) (h : s2 < n) :
    0 < pohozaevCriticalScaled n s2 := by
  unfold pohozaevCriticalScaled
  exact Int.sub_pos.mpr h

theorem critical_sobolev_denom_dim2_s_half : 2 * 2 - 2 = 2 := by rfl

theorem critical_sobolev_cancel (n s2 : Int) :
    n * (n - s2) - (n - s2) * n = 0 := by
  rw [Int.mul_comm n (n - s2), Int.sub_self]

theorem trace_window_s_lt_1_double : (1 : Int) < 2 := by decide

theorem trace_window_r_lower_lt_upper : (1 : Int) < 3 := by decide

theorem sobolev_trace_q_between_bounds : (3 : Int) < 4 := by decide

theorem nearby_domain_eps_bound (e : Int) (he : 2 * e < 1) :
    nearbyEpsDoubled e < 1 := by
  exact he

theorem domain_energy_l2_cancel (e0 e1 e2 : Int) :
    (e0 - e1) - (e0 - e2) = e2 - e1 := by
  rw [@Int.sub_eq_add_neg (e0 - e1) (e0 - e2), @Int.sub_eq_add_neg e0 e1, @Int.sub_eq_add_neg e0 e2]
  rw [Int.neg_add, Int.neg_neg, Int.add_assoc e0 (-e1) (-e0 + e2)]
  rw [Int.add_left_comm (-e1) (-e0) e2, ← Int.add_assoc e0 (-e0) (-e1 + e2)]
  rw [Int.add_right_neg e0, Int.zero_add, Int.add_comm (-e1) e2]
  exact (@Int.sub_eq_add_neg e2 e1).symm

theorem resolvent_resolvent_diff_sign (a b : Int) (h : a ≤ b) :
    0 ≤ b - a := by
  exact Int.sub_nonneg.mpr h

theorem balakrishnan_complement_pos (lam t : Int) (ht : 0 < t) :
    0 < (lam + t) - lam := by
  rw [Int.add_comm lam t, Int.add_sub_cancel]
  exact ht

theorem scaling_exponent_monotone_n (n1 n2 s2 : Int) (h : n1 ≤ n2) :
    pohozaevCriticalScaled n1 s2 ≤ pohozaevCriticalScaled n2 s2 := by
  unfold pohozaevCriticalScaled
  exact Int.sub_le_sub_right h s2

theorem scaling_exponent_antitone_s (n s1 s2 : Int) (h : s1 ≤ s2) :
    pohozaevCriticalScaled n s2 ≤ pohozaevCriticalScaled n s1 := by
  unfold pohozaevCriticalScaled
  exact Int.sub_le_sub_left h n

theorem spectral_weight_sq_nonneg (v : Int) : 0 ≤ v * v := by
  cases Int.le_total 0 v with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -v := Int.neg_nonneg.mpr h
    have hsq : v * v = (-v) * (-v) := (Int.neg_mul_neg v v).symm
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem dimension_ge2_pos (n : Int) (h : 2 ≤ n) : 0 < n := by
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) h

end ResolventPohozaevSpectralFractional
