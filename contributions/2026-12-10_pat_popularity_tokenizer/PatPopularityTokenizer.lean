namespace PatPopularityTokenizer

theorem ema_convex_sum_invariant (rho e1 e2 b1 b2 : Int)
    (he : e1 + e2 = 1) (hb : b1 + b2 = 1) :
    (rho * e1 + (1 - rho) * b1) + (rho * e2 + (1 - rho) * b2) = 1 := by
  have g : rho * e1 + (1 - rho) * b1 + (rho * e2 + (1 - rho) * b2) =
      rho * (e1 + e2) + (1 - rho) * (b1 + b2) := by
    rw [Int.mul_add, Int.mul_add]
    ac_rfl
  rw [g, he, hb, Int.mul_one, Int.mul_one, Int.add_comm rho (1 - rho), Int.sub_add_cancel]

theorem rq_residual_telescoping (r0 c1 c2 : Int) :
    ((r0 - c1) - c2) + (c1 + c2) = r0 := by
  simp only [Int.sub_eq_add_neg]
  have g : r0 + -c1 + -c2 + (c1 + c2) = r0 + ((-c1 + c1) + (-c2 + c2)) := by ac_rfl
  rw [g, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem codebook_mass_partition (p0 p1 ptot : Int) (h : p0 + p1 = ptot) :
    ptot - p0 = p1 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem fair_alpha_range_nonneg (hits cap : Int) (h : hits <= cap) :
    0 <= cap - hits :=
  Int.sub_nonneg_of_le h

theorem popularity_weighting_nonneg (pop loss : Int) (hp : 0 <= pop) (hl : 0 <= loss) :
    0 <= pop * loss :=
  Int.mul_nonneg hp hl

theorem codebook_layers_pos (l : Nat) : 0 < l + 1 := Nat.zero_lt_succ l

theorem codebook_size_pos (m : Nat) (hm : 1 <= m) :
    0 < m :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hm

theorem tokenizer_total_loss_add (lb lp lam : Int)
    (h1 : 0 <= lb) (h2 : 0 <= lp) (hl : 0 <= lam) :
    0 <= lb + lam * lp :=
  Int.add_nonneg h1 (Int.mul_nonneg hl h2)

theorem rq_commit_beta_nonneg (beta d : Int) (hb : 0 <= beta) (hd : 0 <= d) :
    0 <= beta * d :=
  Int.mul_nonneg hb hd

theorem item_interaction_sum_nonneg (u1 u2 : Int) (h1 : 0 <= u1) (h2 : 0 <= u2) :
    0 <= u1 + u2 :=
  Int.add_nonneg h1 h2

theorem uniform_prior_balance (m : Nat) :
    m * 1 = m :=
  Nat.mul_one m

theorem batch_ema_weight_complement (r : Int) :
    r + (1 - r) = 1 := by
  rw [Int.add_comm r (1 - r), Int.sub_add_cancel]

theorem softmax_weight_sum_one (q1 q2 : Int) (h : q1 + q2 = 1) :
    1 - q1 = q2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem autoregressive_prefix_len (l : Nat) (hl : 1 <= l) :
    l - 1 < l := by
  have hs := Nat.sub_add_cancel hl
  rw [<- hs]
  exact Nat.lt_succ_self (l - 1)

theorem popularity_rank_monotone (p1 p2 p3 : Int) (h1 : p1 <= p2) (h2 : p2 <= p3) :
    p1 <= p3 :=
  Int.le_trans h1 h2

theorem tail_item_exposure_gain (f1 f2 : Int) (h : f1 <= f2) :
    0 <= f2 - f1 :=
  Int.sub_nonneg_of_le h

theorem semantic_id_tuple_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem quantization_zero_error_match (r c : Int) (h : r = c) :
    r - c = 0 := by
  rw [h, Int.sub_self]

theorem temperature_scale_pos (s tau : Int) (hs : 0 < s) (ht : 0 < tau) :
    0 < s * tau :=
  Int.mul_pos hs ht

theorem batch_size_nonempty (b : Nat) : 0 < b + 1 := Nat.zero_lt_succ b

end PatPopularityTokenizer
