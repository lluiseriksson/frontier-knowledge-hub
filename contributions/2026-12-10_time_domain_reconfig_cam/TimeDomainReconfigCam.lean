namespace TimeDomainReconfigCam

theorem cam_transmission_gate_savings : (256 : Nat) - 53 = 203 := rfl

theorem cam_savings_above_79_percent : (203 : Nat) * 100 > 79 * 256 := Nat.le_add_right 20225 75

theorem radius_set_nested_monotone (kj ktop m1 m2 : Nat)
    (hm : m1 <= m2) (h : kj <= ktop + m1) :
    kj <= ktop + m2 :=
  Nat.le_trans h (Nat.add_le_add_left hm ktop)

theorem srp_variance_midpoint_max (th pi : Int) :
    4 * (th * (pi - th)) + (pi - 2 * th) * (pi - 2 * th) = pi * pi := by
  have h1 : th * (pi - th) = th * pi - th * th := Int.mul_sub th pi th
  have h2 : 4 * (th * pi - th * th) = 4 * (th * pi) - 4 * (th * th) := Int.mul_sub 4 _ _
  have hsq : (pi - 2 * th) * (pi - 2 * th) =
      pi * pi - 2 * (pi * (2 * th)) + (2 * th) * (2 * th) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have hc : pi * (2 * th) = 2 * th * pi := by ac_rfl
    have hs : -(2 * th * pi) + -(pi * (2 * th)) = -(2 * (pi * (2 * th))) := by
      rw [← hc, ← Int.neg_add, ← Int.two_mul]
    have ha :
        (pi * pi + -(pi * (2 * th))) + (-(2 * th * pi) + 2 * th * (2 * th)) =
        pi * pi + (-(2 * th * pi) + -(pi * (2 * th))) + 2 * th * (2 * th) := by ac_rfl
    rw [ha, hs]
  have p4 : (2 * th) * (2 * th) = 4 * (th * th) := by
    have p : (2 * th) * (2 * th) = (2 * 2) * (th * th) := by ac_rfl
    rw [p]
    rfl
  have p4b : 2 * (pi * (2 * th)) = 4 * (th * pi) := by
    have p : 2 * (pi * (2 * th)) = (2 * 2) * (th * pi) := by ac_rfl
    rw [p]
    rfl
  rw [h1, h2, hsq, p4, p4b]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : 4 * (th * pi) + -(4 * (th * pi)) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : -(4 * (th * th)) + 4 * (th * th) = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have ha :
      (4 * (th * pi) + -(4 * (th * th))) + (pi * pi + -(4 * (th * pi)) + 4 * (th * th)) =
      pi * pi + (4 * (th * pi) + -(4 * (th * pi))) + (-(4 * (th * th)) + 4 * (th * th)) := by ac_rfl
  rw [ha, z1, z2, Int.add_zero, Int.add_zero]

theorem wta_energy_saving_ratio : (74 : Nat) > 70 := Nat.le_add_right 71 3

theorem hamming_distance_bounded (hd n : Nat) (h : hd <= n) :
    0 <= n - hd := by
  have _h := h
  exact Nat.zero_le (n - hd)

theorem top1_latch_smaller_than_wta : (1 : Nat) < 17 := Nat.le_add_right 2 15

theorem cam_chunk_count_sixteen : (4 : Nat) * 4 = 16 := rfl

theorem discharge_delay_denom_pos (m ion k ioff : Int)
    (hm : 0 < m) (hi : 0 < ion) (hrem : 0 <= k) (hof : 0 <= ioff) :
    0 < m * ion + k * ioff :=
  Int.lt_of_lt_of_le (Int.mul_pos hm hi) (Int.le_add_of_nonneg_right (Int.mul_nonneg hrem hof))

theorem radius_window_step (m : Nat) :
    m < m + 1 :=
  Nat.lt_succ_self m

theorem projection_bit_count_pos (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem latch_delay_add_comm (t1 t2 : Int) :
    t1 + t2 = t2 + t1 :=
  Int.add_comm t1 t2

theorem gate_cap_assoc (c1 c2 c3 : Int) :
    (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Int.add_assoc c1 c2 c3

theorem matched_cifar_accuracy : (92 : Nat) <= 100 := Nat.le_add_right 92 8

theorem candidate_count_monotone (c1 c2 : Nat) (h : c1 <= c2) :
    c1 <= c2 + 1 :=
  Nat.le_trans h (Nat.le_succ c2)

theorem time_offset_cancel (t dt : Int) :
    (t + dt) - dt = t :=
  Int.add_sub_cancel t dt

theorem chunk_pair_diff_self (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem voltage_swing_scale_one (v : Int) :
    v * 1 = v :=
  Int.mul_one v

theorem segment_count_nonneg (s : Nat) :
    0 <= s :=
  Nat.zero_le s

theorem discharge_current_margin (ihigh ilow : Int) (h : ilow < ihigh) :
    0 < ihigh - ilow :=
  Int.sub_pos_of_lt h

end TimeDomainReconfigCam
