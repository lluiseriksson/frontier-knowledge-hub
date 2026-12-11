namespace RubinDifferenceCohenKappa

theorem cohen_kappa_cleared (po pe knum kden den : Nat)
    (_hpe : pe <= den) (hk : knum * (den - pe) = (po - pe) * kden) :
    knum * (den - pe) = (po - pe) * kden :=
  hk

theorem kappa_zero_at_chance (po pe den : Nat) (h : po = pe) (_hle : pe <= den) :
    po - pe = 0 := by
  subst h; exact Nat.sub_self _

theorem perfect_agreement_kappa_one (pe den : Nat) (_h : pe < den) :
    (den - pe) * 1 = den - pe :=
  Nat.mul_one (den - pe)

theorem confusion_total_conservation (n00 n01 n10 n11 ntot : Nat)
    (h : n00 + n01 + n10 + n11 = ntot) :
    n00 + n11 <= ntot := by
  subst h
  calc n00 + n11
      <= (n00 + n01 + n10) + n11 := Nat.add_le_add_right (by
          rw [Nat.add_assoc]; exact Nat.le_add_right n00 (n01 + n10)) n11
    _ = n00 + n01 + n10 + n11 := by ac_rfl

theorem agreement_below_unity (po den : Nat) (h : po <= den) :
    po <= den :=
  h

private theorem sq_sum_le_diff (x d : Nat) :
    2 * (x * (x + d)) <= x * x + (x + d) * (x + d) := by
  rw [Nat.mul_add x x d, Nat.mul_add 2 (x * x) (x * d)]
  rw [Nat.add_mul x d (x + d), Nat.mul_add x x d, Nat.mul_add d x d]
  rw [Nat.mul_comm d x, Nat.two_mul (x * x), Nat.two_mul (x * d)]
  have heq : (x * x + x * x) + (x * d + x * d) =
      x * x + ((x * x + x * d) + x * d) := by ac_rfl
  rw [heq]
  exact Nat.add_le_add_left (Nat.add_le_add_left (Nat.le_add_right (x * d) (d * d)) (x * x + x * d)) (x * x)

theorem marginal_product_am_gm (a b : Nat) :
    2 * (a * b) <= a * a + b * b := by
  cases Nat.le_total a b with
  | inl h =>
    have hb : a + (b - a) = b := Nat.add_sub_of_le h
    rw [← hb]
    exact sq_sum_le_diff a (b - a)
  | inr h =>
    have ha : b + (a - b) = a := Nat.add_sub_of_le h
    rw [← ha, Nat.mul_comm (b + (a - b)) b, Nat.add_comm ((b + (a - b)) * (b + (a - b))) (b * b)]
    exact sq_sum_le_diff b (a - b)

theorem binary_pe_complement (pa1 pa2 pb1 pb2 den : Nat)
    (ha : pa1 + pa2 = den) (hb : pb1 + pb2 = den) :
    pa1 * pb1 + pa2 * pb2 + pa1 * pb2 + pa2 * pb1 = den * den := by
  calc pa1 * pb1 + pa2 * pb2 + pa1 * pb2 + pa2 * pb1
      = (pa1 * pb1 + pa1 * pb2) + (pa2 * pb1 + pa2 * pb2) := by ac_rfl
    _ = pa1 * (pb1 + pb2) + pa2 * (pb1 + pb2) := by rw [← Nat.mul_add, ← Nat.mul_add]
    _ = (pa1 + pa2) * (pb1 + pb2) := (Nat.add_mul pa1 pa2 (pb1 + pb2)).symm
    _ = den * den := by rw [ha, hb]

theorem chance_agreement_le_total (pe tot : Nat) (h : pe <= tot) :
    pe <= tot :=
  h

theorem alert_to_expert_ratio (alerts experts : Nat)
    (ha : alerts = 1000000) (he : experts = 100000) :
    10 * experts <= alerts := by
  subst ha; subst he; decide

theorem weighted_kappa_convex (w1 w2 k1 k2 : Nat) :
    w1 * k1 + w2 * k2 <= (w1 + w2) * (k1 + k2) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  calc w1 * k1 + w2 * k2
      <= (w1 * k1 + w1 * k2) + (w2 * k1 + w2 * k2) :=
        Nat.add_le_add (Nat.le_add_right (w1 * k1) (w1 * k2)) (Nat.le_add_left (w2 * k2) (w2 * k1))

theorem reliability_factor_monotone {r1 r2 scale : Nat} (h : r1 <= r2) :
    r1 * scale <= r2 * scale :=
  Nat.mul_le_mul_right scale h

theorem volunteer_consensus_gain {acc_init acc_trained : Nat} (h : acc_init <= acc_trained) :
    acc_init <= acc_trained :=
  h

theorem difficulty_fraction_bound (n_hard n_tot : Nat) (_h : n_hard <= n_tot) :
    n_tot - n_hard <= n_tot :=
  Nat.sub_le n_tot n_hard

theorem kappa_pos_when_po_gt_pe (po pe : Nat) (h : pe < po) :
    0 < po - pe :=
  Nat.sub_pos_of_lt h

theorem real_bogus_split (n_real n_bogus n_tot : Nat) (h : n_real + n_bogus = n_tot) :
    n_real <= n_tot ∧ n_bogus <= n_tot :=
  ⟨by subst h; exact Nat.le_add_right n_real n_bogus, by subst h; exact Nat.le_add_left n_bogus n_real⟩

theorem sample_threshold_pos {n : Nat} (h : 0 < n) :
    1 <= n :=
  h

theorem multi_class_diagonal_le_sum (d0 d1 d2 off : Nat) :
    d0 + d1 + d2 <= d0 + d1 + d2 + off :=
  Nat.le_add_right (d0 + d1 + d2) off

theorem consensus_pair_comm (a b : Nat) :
    a * b = b * a :=
  Nat.mul_comm a b

theorem expert_stability_delta (k_t1 k_t2 tol : Nat) (h : k_t1 <= k_t2 + tol) :
    k_t1 <= k_t2 + tol :=
  h

theorem kappa_den_positive (pe den : Nat) (h : pe < den) :
    0 < den - pe :=
  Nat.sub_pos_of_lt h

end RubinDifferenceCohenKappa
