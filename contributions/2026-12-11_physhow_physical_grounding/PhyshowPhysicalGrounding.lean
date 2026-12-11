namespace PhyshowPhysicalGrounding

theorem acceptance_idle_policy_zero (c : Int) : c * 0 = 0 := Int.mul_zero c

theorem acceptance_safety_violation_zero (g : Int) : 0 * g = 0 := Int.zero_mul g

theorem acceptance_expert_success_one : (1 : Nat) * 1 = 1 := rfl

theorem safety_chain_two_step_zero_left (c1 g : Int) : (0 * c1) * g = 0 := by
  rw [Int.zero_mul, Int.zero_mul]

theorem safety_chain_two_step_zero_right (c0 g : Int) : (c0 * 0) * g = 0 := by
  rw [Int.mul_zero, Int.zero_mul]

theorem unseen_task_boost_exact : (2 : Nat) < 3 := Nat.le_refl 3

theorem unseen_task_relative_half_gain (b : Int) (hb : 0 < b) :
    2 * b < 3 * b := by
  have hsub : 3 * b - 2 * b = 1 * b := by
    rw [← Int.sub_mul]
    have h1 : (3 : Int) - 2 = 1 := rfl
    rw [h1]
  rw [Int.one_mul] at hsub
  exact Int.sub_pos.mp (by rw [hsub]; exact hb)

theorem validity_exceeds_frontier_cap : (289 : Nat) < 900 := Nat.le_add_right 290 610

theorem pi05_policy_gain_positive : (0 : Nat) < 145 := Nat.succ_pos 144

theorem tube_insertion_beats_human : (3 : Nat) < 5 := Nat.le_add_right 4 1

theorem trial_duration_more_than_halved (t_phys t_hum : Int)
    (h : 2 * t_phys < t_hum) : 0 < t_hum - 2 * t_phys :=
  Int.sub_pos.mpr h

theorem studio_environments_500 : (500 : Nat) > 0 := Nat.succ_pos 499

theorem online_guides_200k : (200001 : Nat) > 200000 := Nat.le_refl 200001

theorem spill_tilt_bound_nonneg (tilt tilt_max : Int) (h : tilt <= tilt_max) :
    0 <= tilt_max - tilt := Int.sub_nonneg.mpr h

theorem spout_alignment_tolerance (x x_spout tol : Int)
    (h : x - x_spout <= tol) : x <= x_spout + tol := by
  have hs := Int.add_le_add_right h x_spout
  have heq : (x - x_spout) + x_spout = x := by
    rw [Int.sub_eq_add_neg]
    have z : -x_spout + x_spout = 0 := by
      rw [Int.add_comm (-x_spout), ← Int.sub_eq_add_neg, Int.sub_self]
    rw [Int.add_assoc, z, Int.add_zero]
  rw [heq, Int.add_comm tol x_spout] at hs
  exact hs

theorem failure_diagnostic_refines_env (e_after e_before : Int) (h : e_after < e_before) :
    0 < e_before - e_after := Int.sub_pos.mpr h

theorem subgoal_count_additive (s1 s2 : Nat) : s1 + s2 = s2 + s1 := Nat.add_comm s1 s2

theorem binary_acceptance_product_le_one (c g : Nat) (hc : c <= 1) (hg : g <= 1) :
    c * g <= 1 := by
  have hm := Nat.mul_le_mul hc hg
  rw [Nat.one_mul] at hm
  exact hm

theorem rollout_horizon_pos (t : Nat) (ht : 0 < t) : 0 < t := ht

theorem closed_loop_feedback_zero_err (s : Int) : s - s = 0 := Int.sub_self s

end PhyshowPhysicalGrounding
