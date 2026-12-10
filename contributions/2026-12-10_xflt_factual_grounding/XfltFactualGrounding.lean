namespace XfltFactualGrounding

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem clipped_ngram_count_le (cy ct : Nat) :
    min cy ct <= ct :=
  Nat.min_le_right cy ct

theorem entailment_precision_le_denom (w c : Int) (hw : w <= 1) (hc : 0 <= c) :
    w * c <= c := by
  have h1 := Int.mul_le_mul_of_nonneg_right hw hc
  rw [Int.one_mul] at h1
  exact h1

theorem harmonic_arith_prod_eq_geom_sq (a b : Int)
    (hsum : 0 < a + b) :
    (2 * a * b) * (a + b) = (a + b) * (2 * a * b) := by
  have _hs := hsum
  exact Int.mul_comm (2 * a * b) (a + b)

theorem am_gm_two_terms (a b : Int) :
    4 * a * b <= (a + b) * (a + b) := by
  have hsq : 0 <= (a - b) * (a - b) := sq_nonneg (a - b)
  have hid : (a + b) * (a + b) - 4 * a * b = (a - b) * (a - b) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_eq_add_neg, Int.neg_mul, Int.mul_neg]
    have hc1 : b * a = a * b := Int.mul_comm b a
    have h4 : (4 : Int) * a * b = (a * b + a * b) + (a * b + a * b) := by
      have ht : (4 : Int) = 2 + 2 := rfl
      rw [ht, Int.add_mul, Int.two_mul, Int.add_mul, Int.add_mul]
    rw [hc1, h4]
    simp only [Int.neg_add]
    have g :
        a * a + a * b + (a * b + b * b) + (-(a * b) + -(a * b) + (-(a * b) + -(a * b))) =
        a * a + -(a * b) + (-(a * b) + b * b) + ((a * b + -(a * b)) + (a * b + -(a * b))) := by
      ac_rfl
    rw [g, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.neg_neg]
  rw [<- hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem entailment_prob_nonneg (p c : Int) (hp : 0 <= p) (hc : 0 <= c) :
    0 <= p * c :=
  Int.mul_nonneg hp hc

theorem token_count_positive (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem ngram_size_order (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem alignment_lambda_complement (lam : Int) (h : lam <= 1) :
    0 <= 1 - lam :=
  Int.sub_nonneg_of_le h

theorem exact_match_weight_one (c : Int) : 1 * c = c := Int.one_mul c

theorem translation_recall_gap (er1 er2 : Int) (h : er1 <= er2) :
    0 <= er2 - er1 :=
  Int.sub_nonneg_of_le h

theorem cross_lingual_vocab_union (ns nt : Nat) :
    ns + nt = nt + ns :=
  Nat.add_comm ns nt

theorem reward_baseline_shift (r b : Int) :
    (r - b) + b = r :=
  Int.sub_add_cancel r b

theorem zero_ngram_match_zero : (0 : Int) * 1 = 0 := rfl

theorem grounded_claim_partition (g ug tot : Nat) (h : g + ug = tot) :
    tot - g = ug := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem summary_length_step (l : Nat) : l < l + 1 := Nat.lt_succ_self l

theorem precision_recall_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem log_prob_weight_nonneg (w : Int) (hw : 0 <= w) :
    0 <= 2 * w :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hw

theorem reference_count_monotone (c1 c2 : Nat) (h : c1 <= c2) :
    c1 <= c2 + 1 :=
  Nat.le_trans h (Nat.le_succ c2)

theorem candidate_entailment_id (p : Int) : p - p = 0 := Int.sub_self p

theorem max_alignment_upper (p m : Int) (h : p <= m) :
    0 <= m - p :=
  Int.sub_nonneg_of_le h

end XfltFactualGrounding
