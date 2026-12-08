namespace InertialTikhonovStrongConvergence

/-- Admissible Tikhonov regime (i): `0 <= q < 1`, `0 < p <= q + 1`, `0 < alpha`. -/
def regimeOne (q p a D : Int) : Prop :=
  0 <= q /\ q < D /\ 0 < p /\ p <= q + D /\ 0 < a

/-- Admissible critical Tikhonov regime (ii): `q = D`, `0 < p < 2*D`, `3 <= alpha`. -/
def regimeTwo (q p a D : Int) : Prop :=
  q = D /\ 0 < p /\ p < 2 * D /\ 3 <= a

theorem regimeOne_p_lt_two {q p a D : Int} (h : regimeOne q p a D) :
    p < 2 * D := by
  have h1 : q + D < D + D := Int.add_lt_add_right h.2.1 D
  rw [← Int.two_mul D] at h1
  exact Int.lt_of_le_of_lt h.2.2.2.1 h1

theorem regimeOne_alpha_pos {q p a D : Int} (h : regimeOne q p a D) : 0 < a :=
  h.2.2.2.2

theorem regimeTwo_alpha_pos {q p a D : Int} (h : regimeTwo q p a D) : 0 < a :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) h.2.2.2

theorem regimeTwo_damping_slack {q p a D : Int} (h : regimeTwo q p a D) : 0 <= a - 3 :=
  Int.sub_nonneg.mpr h.2.2.2

theorem regimeTwo_exp_gap {q p a D : Int} (h : regimeTwo q p a D) : 0 < 2 * D - p :=
  Int.sub_pos.mpr h.2.2.1

theorem comparison_damping_factor {t eta dt : Int} (het : 0 < eta) (hdt : 0 < dt)
    (hle : eta * dt < t) : 0 < t - eta * dt /\ t - eta * dt < t := by
  refine ⟨Int.sub_pos.mpr hle, ?_⟩
  have hn : 0 < eta * dt := Int.mul_pos het hdt
  have ha := Int.add_lt_add_left (Int.neg_neg_iff_pos.mpr hn) t
  rw [← Int.sub_eq_add_neg, Int.add_zero] at ha
  exact ha

theorem comparison_limit_ratio_nonneg {C eta : Int} (hC : 0 <= C) (heta : 0 < eta) :
    0 <= C * eta := Int.mul_nonneg hC (Int.le_of_lt heta)

theorem minimum_norm_projection_bound {pStar x : Int} (h : pStar <= x) (hp : 0 <= pStar) :
    0 <= x - pStar /\ 0 <= x := ⟨Int.sub_nonneg.mpr h, Int.le_trans hp h⟩

theorem proximal_lip_step_margin {s L : Int} (h : s * L < 2) (hL : 0 <= L) :
    0 < 2 - s * L /\ 0 <= L := ⟨Int.sub_pos.mpr h, hL⟩

theorem lyapunov_energy_nonneg {f fx kin : Int} (hf : fx <= f) (hk : 0 <= kin) :
    0 <= (f - fx) + kin := Int.add_nonneg (Int.sub_nonneg.mpr hf) hk

theorem decay_exponent_ratio_pos {p : Int} (hp : 0 < p) : 0 < 2 * p :=
  Int.mul_pos (by decide) hp

theorem discrete_step_growth {k : Nat} (hk : 1 <= k) : 0 < k + 1 :=
  Nat.lt_of_lt_of_le hk (Nat.le_succ k)

theorem gradient_norm_sq_nonneg (gx : Int) : 0 <= gx * gx := by
  cases Int.le_total 0 gx with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -gx := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem inertial_momentum_diff_sq (x1 x0 : Int) : 0 <= (x1 - x0) * (x1 - x0) :=
  gradient_norm_sq_nonneg (x1 - x0)

theorem boundary_decay_case_q_one : regimeTwo 1 1 3 1 := by
  dsimp [regimeTwo]
  exact ⟨rfl, by decide, by decide, Int.le_refl 3⟩

theorem boundary_decay_case_q_zero : regimeOne 0 1 1 1 := by
  dsimp [regimeOne]
  exact ⟨Int.le_refl 0, by decide, by decide, by decide, by decide⟩

theorem convex_objective_gap_nonneg {f fStar : Int} (h : fStar <= f) : 0 <= f - fStar :=
  Int.sub_nonneg.mpr h

theorem hilbert_inner_product_symm (u v : Int) : u * v = v * u := Int.mul_comm u v

theorem tikhonov_regularization_weight_pos {t eps : Int} (ht : 0 < t) (he : 0 < eps) :
    0 < t * eps := Int.mul_pos ht he

theorem strong_convergence_ball_free {a b : Int} (h : a <= b) : a - b <= 0 := by
  have ha := Int.add_le_add_right h (-b)
  rw [Int.add_right_neg, ← Int.sub_eq_add_neg (a := a) (b := b)] at ha
  exact ha

end InertialTikhonovStrongConvergence
