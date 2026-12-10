namespace MultimodalOpensetTta

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem laplace_precision_positive (ns f tau0 : Int)
    (hn : 0 <= ns) (hf : 0 <= f) (ht : 0 < tau0) :
    0 < ns * f + tau0 :=
  Int.lt_of_lt_of_le ht (Int.le_add_of_nonneg_left (Int.mul_nonneg hn hf))

theorem damped_precision_monotone (ls damp : Int) (hd : 0 <= damp) :
    ls <= ls + damp :=
  Int.le_add_of_nonneg_right hd

theorem anchor_quadratic_nonneg (l d : Int) (hl : 0 <= l) :
    0 <= l * (d * d) :=
  Int.mul_nonneg hl (sq_nonneg d)

theorem anchor_zero_at_prior (l t : Int) :
    l * ((t - t) * (t - t)) = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem map_objective_dominates_anchor (l_data l_div l_anc : Int)
    (hd : 0 <= l_data) (hv : 0 <= l_div) :
    l_anc <= l_data + l_div + l_anc :=
  Int.le_add_of_nonneg_left (Int.add_nonneg hd hv)

theorem entropy_amplification_sum (uae lamp amp : Int)
    (hu : 0 <= uae) (hl : 0 <= lamp) (ha : 0 <= amp) :
    0 <= uae + lamp * amp :=
  Int.add_nonneg hu (Int.mul_nonneg hl ha)

theorem fisher_diag_trace_nonneg (f1 f2 f3 : Int)
    (h1 : 0 <= f1) (h2 : 0 <= f2) (h3 : 0 <= f3) :
    0 <= f1 + f2 + f3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem prior_precision_scale (ns eps fmean : Int)
    (hn : 0 <= ns) (he : 0 <= eps) (hf : 0 <= fmean) :
    0 <= eps * (ns * fmean) :=
  Int.mul_nonneg he (Int.mul_nonneg hn hf)

theorem openset_margin_nonneg (conf thr : Int) (h : thr <= conf) :
    0 <= conf - thr :=
  Int.sub_nonneg_of_le h

theorem isotropic_anchor_symm (t1 t0 : Int) :
    (t1 - t0) * (t1 - t0) = (t0 - t1) * (t0 - t1) := by
  have hflip : t1 - t0 = -(t0 - t1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm t1 (-t0)
  rw [hflip]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem batch_size_positive (b : Nat) : 0 < b + 1 := Nat.zero_lt_succ b

theorem diversity_loss_scaled (ldiv div : Int) (hl : 0 <= ldiv) (hd : 0 <= div) :
    0 <= ldiv * div :=
  Int.mul_nonneg hl hd

theorem multimodal_fusion_linearity (a1 a2 w : Int) :
    w * (a1 + a2) = w * a1 + w * a2 :=
  Int.mul_add w a1 a2

theorem posterior_log_additive (ls lt ld : Int) :
    (ls + lt) + ld = ls + (lt + ld) :=
  Int.add_assoc ls lt ld

theorem source_sample_count_pos (ns : Nat) (h : 1 <= ns) :
    0 < ns :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) h

theorem test_time_step_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    t1 <= t2 + 1 :=
  Nat.le_trans h (Nat.le_succ t2)

theorem parameter_shift_triangle (a b c : Int) :
    (a - b) + (b - c) = a - c := by
  simp only [Int.sub_eq_add_neg]
  have g : a + -b + (b + -c) = a + -c + (-b + b) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_zero]

theorem uncertainty_weight_unit_bound (g : Int) (h : g <= 1) :
    0 <= 1 - g :=
  Int.sub_nonneg_of_le h

theorem precision_floor_ratio : (1 : Int) + 100 = 101 := rfl

theorem anchor_regularization_weight_pos (lam : Int) (hl : 0 < lam) :
    0 < lam + lam :=
  Int.add_pos hl hl

end MultimodalOpensetTta
