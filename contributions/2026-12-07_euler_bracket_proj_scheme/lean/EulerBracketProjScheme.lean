namespace EulerBracketProjScheme

def projSpaceCountF (p n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => p ^ (k + 1) + projSpaceCountF p k

def recoveryWitnessDeg (m : Nat) : Nat :=
  3 * m

def eulerBracketFactor (m n : Int) : Int :=
  n - m

theorem p0_size_one (p : Nat) :
    projSpaceCountF p 0 = 1 := rfl

theorem p1_size_formula (p : Nat) :
    projSpaceCountF p 1 = p + 1 := by
  change p ^ 1 + 1 = p + 1
  rw [Nat.pow_one]

theorem p2_size_f7 :
    projSpaceCountF 7 2 = 57 := by decide

theorem p2_size_f2 :
    projSpaceCountF 2 2 = 7 := by decide

theorem recovery_deg_diff (m : Nat) :
    recoveryWitnessDeg m - m = 2 * m := by
  unfold recoveryWitnessDeg
  have h : 3 * m = 2 * m + 1 * m := Nat.add_mul 2 1 m
  rw [Nat.one_mul] at h
  rw [h, Nat.add_sub_cancel]

theorem recovery_second_step_diff (m : Nat) :
    (m + recoveryWitnessDeg m) - m = 3 * m := by
  unfold recoveryWitnessDeg
  rw [Nat.add_comm m (3 * m), Nat.add_sub_cancel]

theorem recovery_step_pos (m : Nat) (hm : 1 <= m) :
    2 <= recoveryWitnessDeg m - m := by
  rw [recovery_deg_diff]
  exact Nat.mul_le_mul_left 2 hm

theorem bracket_factor_diag (d : Int) :
    eulerBracketFactor d d = 0 := by
  unfold eulerBracketFactor
  exact Int.sub_self d

theorem bracket_factor_scale (d : Int) (m n : Int) :
    eulerBracketFactor (d * m) (d * n) = d * eulerBracketFactor m n := by
  unfold eulerBracketFactor
  exact (Int.mul_sub d n m).symm

theorem height_regrade_div_mul (d h : Nat) (hd : 0 < d) :
    (d * h) / d = h := by
  rw [Nat.mul_comm, Nat.mul_div_left h hd]

theorem veronese_subring_deg (d k : Nat) :
    d * (k + 1) = d * k + d := Nat.mul_succ d k

theorem sigma_fixed_order_f7 : 2 ^ 3 % 7 = 1 := by decide

theorem proj_pt_normalized_scale (c : Nat) (hc : 1 <= c) :
    1 <= c := hc

theorem marked_hom_deg_add (a b : Nat) :
    a + b = b + a := Nat.add_comm a b

theorem proj_functor_pullback_deg (d m : Nat) :
    d * m = m * d := Nat.mul_comm d m

theorem hom_twist_fixed_points_p2 : 1 + 1 + 1 = 3 := rfl

theorem p_n_size_pos (p n : Nat) :
    1 <= projSpaceCountF p n := by
  induction n with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    unfold projSpaceCountF
    exact Nat.le_trans ih (Nat.le_add_left (projSpaceCountF p k) (p ^ (k + 1)))

theorem p_n_strict_inc (p n : Nat) (hp : 1 <= p) :
    projSpaceCountF p n < projSpaceCountF p (n + 1) := by
  change projSpaceCountF p n < p ^ (n + 1) + projSpaceCountF p n
  have hpow : forall k : Nat, 0 < p ^ k := fun k => by
    induction k with
    | zero => exact Nat.zero_lt_succ 0
    | succ j ih =>
      rw [Nat.pow_succ]
      exact Nat.mul_pos ih hp
  have hpos : 0 < p ^ (n + 1) := hpow (n + 1)
  rw [Nat.add_comm (p ^ (n + 1)) (projSpaceCountF p n)]
  exact Nat.lt_add_of_pos_right hpos

theorem cancel_injective_mul_right (a b u : Int) (h : a = b) :
    a * u = b * u :=
  congrArg (· * u) h

theorem point_quotient_dim_drop (n : Nat) :
    n + 1 - 1 = n := Nat.add_sub_cancel n 1

end EulerBracketProjScheme
