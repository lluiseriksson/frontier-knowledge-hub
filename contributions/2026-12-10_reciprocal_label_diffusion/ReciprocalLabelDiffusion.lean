namespace ReciprocalLabelDiffusion

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem pythagorean_schedule_three_four_five :
    (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem denoising_logit_exact_recovery (ra rb z0 e : Int) :
    (ra * z0 + rb * e) - rb * e = ra * z0 :=
  Int.add_sub_cancel (ra * z0) (rb * e)

theorem guidance_loss_nonneg (p1 q1 p2 q2 : Int) :
    0 <= (p1 - q1) * (p1 - q1) + (p2 - q2) * (p2 - q2) :=
  Int.add_nonneg (sq_nonneg (p1 - q1)) (sq_nonneg (p2 - q2))

theorem guidance_zero_at_agreement (p : Int) :
    (p - p) * (p - p) = 0 := by
  rw [Int.sub_self, Int.zero_mul]

theorem variance_schedule_complement (a : Int) (ha : a <= 1) :
    0 <= 1 - a :=
  Int.sub_nonneg_of_le ha

theorem guidance_scale_nonneg (s g : Int) (hs : 0 <= s) :
    0 <= s * (g * g) :=
  Int.mul_nonneg hs (sq_nonneg g)

theorem denoising_mse_nonneg (e eh : Int) :
    0 <= (e - eh) * (e - eh) :=
  sq_nonneg (e - eh)

theorem diffusion_timestep_count_pos (t : Nat) : 0 < t + 1 := Nat.zero_lt_succ t

theorem class_probability_unit_sum (p1 p2 p3 : Int) (h : p1 + p2 + p3 = 1) :
    1 - (p1 + p2) = p3 := by
  rw [<- h, Int.add_comm (p1 + p2) p3, Int.add_sub_cancel]

theorem zero_guidance_recovers_eps (e : Int) :
    e + 0 * 1 = e := by
  rw [Int.zero_mul, Int.add_zero]

theorem noisy_label_flip_count (n m : Nat) (h : m <= n) :
    (n - m) + m = n :=
  Nat.sub_add_cancel h

theorem timestep_order_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem logit_shift_invariance (z1 z2 c : Int) :
    (z1 + c) - (z2 + c) = z1 - z2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have g : z1 + c + (-z2 + -c) = z1 + -z2 + (c + -c) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem noise_variance_product (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem alpha_bar_monotone (a1 a2 : Int) (h : a1 <= a2) :
    0 <= a2 - a1 :=
  Int.sub_nonneg_of_le h

theorem class_index_comm (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem score_gradient_assoc (g1 g2 g3 : Int) :
    (g1 + g2) + g3 = g1 + (g2 + g3) :=
  Int.add_assoc g1 g2 g3

theorem reverse_step_alpha_pos (a : Int) (ha : 0 < a) :
    0 < 25 * a :=
  Int.mul_pos (Int.le.intro 24 rfl : (0 : Int) < 25) ha

theorem classifier_margin_gap (f1 f2 : Int) (h : f2 < f1) :
    0 < f1 - f2 :=
  Int.sub_pos_of_lt h

theorem clean_data_zero_noise : (0 : Int) * 0 = 0 := rfl

end ReciprocalLabelDiffusion
