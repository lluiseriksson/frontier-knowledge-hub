namespace DhirKvSovereign

theorem kv_cache_per_token_formula (l h d b : Int) :
    2 * l * h * d * b = (2 * l) * (h * (d * b)) := by
  ac_rfl

theorem kv_cache_doubles_with_bytes (l h d b : Int) :
    2 * l * h * d * (2 * b) = 2 * (2 * l * h * d * b) := by
  ac_rfl

theorem kv_cache_nonneg (l h d b : Int)
    (hl : 0 <= l) (hh : 0 <= h) (hd : 0 <= d) (hb : 0 <= b) :
    0 <= 2 * l * h * d * b := by
  have h0 : (0 : Int) <= 2 := Int.le.intro 2 rfl
  exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg h0 hl) hh) hd) hb

theorem kv_cache_monotone_layers (l1 l2 h d b : Int)
    (hl : l1 <= l2) (hh : 0 <= h) (hd : 0 <= d) (hb : 0 <= b) :
    2 * l1 * h * d * b <= 2 * l2 * h * d * b := by
  have h0 : (0 : Int) <= 2 := Int.le.intro 2 rfl
  have h2l : 2 * l1 <= 2 * l2 := Int.mul_le_mul_of_nonneg_left hl h0
  have hhdb : 0 <= h * d * b := Int.mul_nonneg (Int.mul_nonneg hh hd) hb
  have hm := Int.mul_le_mul_of_nonneg_right h2l hhdb
  have e1 : 2 * l1 * h * d * b = (2 * l1) * (h * d * b) := by ac_rfl
  have e2 : 2 * l2 * h * d * b = (2 * l2) * (h * d * b) := by ac_rfl
  rw [e1, e2]
  exact hm

theorem mixture_product_recovery (w1 m1 w2 m2 : Int) :
    (w1 * m1) * (w2 * m2) = (w1 * w2) * (m1 * m2) := by
  ac_rfl

theorem two_domain_weight_sum_comm (w1 m1 w2 m2 : Int) :
    w1 * m1 + w2 * m2 = w2 * m2 + w1 * m1 := by
  rw [Int.add_comm]

theorem mixture_share_le_total (p1 p2 : Int)
    (h2 : 0 <= p2) :
    p1 <= p1 + p2 := by
  have ht := Int.add_le_add_left h2 p1
  rw [Int.add_zero] at ht
  exact ht

theorem mixture_weights_sum_nonneg (p1 p2 : Int)
    (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 :=
  Int.add_nonneg h1 h2

theorem verifier_avg_cleared_nonneg (j p : Int)
    (hj : 0 <= j) (hp : 0 <= p) :
    0 <= j + p :=
  Int.add_nonneg hj hp

theorem verifier_avg_le_two (j p : Int)
    (hj : j <= 1) (hp : p <= 1) :
    j + p <= 2 :=
  Int.add_le_add hj hp

theorem reward_cap_nonneg (nonEmpty m g z : Int)
    (hne : 0 <= nonEmpty) (hg : 0 <= g) (hz : 0 <= z)
    (hm : m = g ∨ m = z) :
    0 <= nonEmpty + m := by
  have hm0 : 0 <= m := by
    match hm with
    | Or.inl heq => rw [heq]; exact hg
    | Or.inr heq => rw [heq]; exact hz
  exact Int.add_nonneg hne hm0

theorem reward_cap_le_upper (nonEmpty m g z : Int)
    (hne : nonEmpty <= 1) (hg : g <= 10)
    (hmg : m <= g) (hmz : m <= z) :
    nonEmpty + m <= 11 := by
  have _guard := hmz
  exact Int.add_le_add hne (Int.le_trans hmg hg)

theorem gqa_head_count_div (h hkv g : Int) (heq : h = hkv * g) :
    h + h = 2 * (hkv * g) := by
  rw [heq, Int.two_mul]

theorem gqa_total_kv_layers (l b h d n : Int) :
    n * (2 * l * h * d * b) = 2 * n * l * h * d * b := by
  ac_rfl

theorem token_count_linearity (t1 t2 d : Int) :
    (t1 + t2) * d = t1 * d + t2 * d :=
  Int.add_mul t1 t2 d

theorem rms_sq_sum_nonneg (x1 x2 : Int) :
    0 <= x1 * x1 + x2 * x2 := by
  have hsq : ∀ x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (hsq x1) (hsq x2)

theorem empty_response_penalty_gap (rEmpty rNonEmpty : Int)
    (h : rEmpty <= rNonEmpty) :
    0 <= rNonEmpty - rEmpty :=
  Int.sub_nonneg_of_le h

theorem scaling_epoch_total_tokens (s bs seq : Int)
    (hs : 0 <= s) (hbs : 0 <= bs) (hseq : 0 <= seq) :
    0 <= s * bs * seq :=
  Int.mul_nonneg (Int.mul_nonneg hs hbs) hseq

theorem bf16_two_byte_width : (2 : Int) * 1 = 2 := rfl

theorem ratio_cross_cancel (r1 r2 w1 w2 : Int)
    (h : r1 * w2 = r2 * w1) :
    r1 * w2 - r2 * w1 = 0 := by
  rw [h, Int.sub_self]

end DhirKvSovereign
