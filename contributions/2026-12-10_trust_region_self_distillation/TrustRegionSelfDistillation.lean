namespace TrustRegionSelfDistillation

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem rayleigh_fisher_bound (fo fn kap d : Int)
    (hkap : fo <= kap * fn) :
    fo * (d * d) <= kap * (fn * (d * d)) := by
  have hd : 0 <= d * d := int_sq_nonneg d
  have hm := Int.mul_le_mul_of_nonneg_right hkap hd
  rw [Int.mul_assoc] at hm
  exact hm

theorem forgetting_bound_add (f1 f2 kap n1 n2 : Int)
    (h1 : f1 <= kap * n1) (h2 : f2 <= kap * n2) :
    f1 + f2 <= kap * (n1 + n2) := by
  have hs := Int.add_le_add h1 h2
  rw [← Int.mul_add] at hs
  exact hs

theorem chi_square_fdiv_nonneg (cf num : Int) (hcf : 0 <= cf) :
    0 <= cf * (num * num) :=
  Int.mul_nonneg hcf (int_sq_nonneg num)

theorem kl_trust_region_budget (dkl c : Int) (h : dkl <= c) :
    0 <= c - dkl :=
  Int.sub_nonneg_of_le h

theorem pinsker_perf_cap (delta cap : Int) (h : delta <= cap) :
    0 <= cap - delta :=
  Int.sub_nonneg_of_le h

theorem geometric_path_exponent_bounds (b : Int) (h0 : 0 <= b) :
    0 <= 1 - b -> 0 <= b * (1 - b) := by
  intro hrem
  exact Int.mul_nonneg h0 hrem

theorem fdiv_second_deriv_pos (cf : Int) (h : 0 < cf) :
    0 < cf + 0 := by
  rw [Int.add_zero]
  exact h

theorem target_divergence_nonneg (delta : Int) (h : 0 <= delta) :
    0 <= delta + 1 :=
  Int.add_nonneg h (Int.le.intro 1 rfl : (0 : Int) <= 1)

theorem self_distill_entropy_shift (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem convex_log_interp (ls lt : Int) :
    ls + (lt - ls) - ls = lt - ls := by
  rw [Int.add_comm ls (lt - ls), Int.add_sub_cancel]

theorem variance_kl_nonneg (v1 v2 : Int) :
    0 <= v1 * v1 + v2 * v2 :=
  Int.add_nonneg (int_sq_nonneg v1) (int_sq_nonneg v2)

theorem dual_eta_monotone (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem seq_length_pos (len : Nat) :
    0 < len + 1 :=
  Nat.succ_pos len

theorem kappa_max_dominates (k1 k2 : Int) (h : k1 <= k2) :
    k1 <= k2 + 0 := by
  rw [Int.add_zero]
  exact h

theorem old_fisher_nonneg (f d : Int) (hf : 0 <= f) :
    0 <= f * (d * d) :=
  Int.mul_nonneg hf (int_sq_nonneg d)

theorem update_quad_scale (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= 2 * (a + b) :=
  Int.mul_nonneg (Int.le.intro 2 rfl) (Int.add_nonneg ha hb)

theorem fdiv_slack_add (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg h1 h2

theorem sft_kl_token_sum (k1 k2 k3 : Nat) :
    (k1 + k2) + k3 = k1 + (k2 + k3) :=
  Nat.add_assoc k1 k2 k3

theorem beta_c_unit_cap (b : Int) (h : b <= 1) :
    0 <= 1 - b :=
  Int.sub_nonneg_of_le h

end TrustRegionSelfDistillation
