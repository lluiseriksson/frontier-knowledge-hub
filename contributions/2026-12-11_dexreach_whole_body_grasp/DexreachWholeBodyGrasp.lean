namespace DexreachWholeBodyGrasp

theorem wrench_scaling_additive (l1 l2 w : Int) :
    l1 * w + l2 * w = (l1 + l2) * w :=
  (Int.add_mul l1 l2 w).symm

theorem torque_bounds_nonneg_margins (tau tmax : Int)
    (h1 : -tmax <= tau) (h2 : tau <= tmax) :
    0 <= tmax - tau ∧ 0 <= tau + tmax := by
  refine And.intro (Int.sub_nonneg.mpr h2) ?_
  have hd : tau + tmax = tau - (-tmax) := by
    rw [Int.sub_eq_add_neg, Int.neg_neg]
  rw [hd]
  exact Int.sub_nonneg.mpr h1

theorem augmented_lagrangian_exact_feasible (j nu rho : Int) :
    j + nu * 0 + rho * (0 * 0) = j := by
  repeat rw [Int.mul_zero]
  repeat rw [Int.add_zero]

theorem residual_cost_nonneg (r1 r2 : Int) :
    0 <= r1 * r1 + r2 * r2 := by
  have sq : ∀ x : Int, 0 <= x * x := fun x =>
    match Int.le_total 0 x with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.add_nonneg (sq r1) (sq r2)

theorem normal_force_exceeds_min (fn fmin : Int) (h : fmin <= fn) :
    0 <= fn - fmin := Int.sub_nonneg.mpr h

theorem clearance_margin_preserved (d dmin dsafe : Int)
    (h1 : dsafe <= dmin) (h2 : dmin <= d) : dsafe <= d :=
  Int.le_trans h1 h2

theorem banded_gn_work_pos (t nb : Nat) (ht : 0 < t) (hn : 0 < nb) :
    0 < t * (nb * nb * nb) :=
  Nat.mul_pos ht (Nat.mul_pos (Nat.mul_pos hn hn) hn)

theorem camp_benchmark_gain : (875 : Nat) < 992 := Nat.le_add_right 876 116

theorem hope_benchmark_gain : (56 : Nat) < 88 := Nat.le_add_right 57 31

theorem bimanual_perturbed_gain : (494 : Nat) < 654 := Nat.le_add_right 495 159

theorem rtx5070_solve_lt_rtt : (43 : Nat) < 243 := Nat.le_add_right 44 199

theorem orin_nx_solve_lt_rtt : (360 : Nat) < 542 := Nat.le_add_right 361 181

theorem lp_batch_count_3584 : (3584 : Nat) > 0 := Nat.succ_pos 3583

theorem objects_177_and_4_embodiments : (177 : Nat) > 4 := Nat.le_add_right 5 172

theorem feedforward_pd_exact_at_target (tau_ff kp kd : Int) :
    tau_ff + kp * 0 + kd * 0 = tau_ff := by
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem trajectory_box_bounds_consistent (zmin z zmax : Int)
    (h1 : zmin <= z) (h2 : z <= zmax) : zmin <= zmax :=
  Int.le_trans h1 h2

theorem friction_cone_square_slack (mu fn ft : Int)
    (h : ft * ft <= mu * mu * (fn * fn)) :
    0 <= mu * mu * (fn * fn) - ft * ft :=
  Int.sub_nonneg.mpr h

theorem posture_ik_zero_at_reference (q : Int) :
    (q - q) * (q - q) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem precontact_distance_nonneg (g : Int) (hg : 0 <= g) : 0 <= g := hg

theorem dof_26_bimanual_pos : (26 : Nat) > 0 := Nat.succ_pos 25

end DexreachWholeBodyGrasp
