namespace BoundedDegreeExpanderSampling

/-- Scaled binomial variance denominator sum of squares `c1^2 + c2^2`. -/
def mcdiarmidDenom (c1 c2 : Int) : Int := c1 * c1 + c2 * c2

/-- Subset complement size `m - t`. -/
def subsetSlack (m t : Nat) : Nat := m - t

theorem maclaurin_two_terms (a b : Int) :
    4 * (a * b) <= (a + b) * (a + b) := by
  have hdiff : (a + b) * (a + b) - 4 * (a * b) = (a - b) * (a - b) := by
    rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    have hL : (a * a + a * b) + (a * b + b * b) = (a * a + b * b) + 2 * (a * b) := by
      rw [← Int.add_assoc (a * a + a * b) (a * b) (b * b)]
      rw [Int.add_assoc (a * a) (a * b) (a * b), ← Int.two_mul (a * b)]
      rw [Int.add_assoc (a * a) (2 * (a * b)) (b * b), Int.add_comm (2 * (a * b)) (b * b)]
      rw [← Int.add_assoc (a * a) (b * b) (2 * (a * b))]
    have hR : (a * a - a * b) - (a * b - b * b) = (a * a + b * b) - 2 * (a * b) := by
      rw [Int.sub_eq_add_neg (a := a * a - a * b) (b := a * b - b * b)]
      rw [Int.sub_eq_add_neg (a := a * b) (b := b * b), Int.neg_add (a := a * b) (b := -(b * b)), Int.neg_neg]
      rw [Int.sub_eq_add_neg (a := a * a) (b := a * b)]
      rw [← Int.add_assoc (a * a + -(a * b)) (-(a * b)) (b * b), Int.add_assoc (a * a) (-(a * b)) (-(a * b))]
      have h2n : -(a * b) + -(a * b) = -(2 * (a * b)) := by
        rw [← Int.neg_add (a := a * b) (b := a * b), ← Int.two_mul (a * b)]
      rw [h2n, Int.add_assoc (a * a) (-(2 * (a * b))) (b * b), Int.add_comm (-(2 * (a * b))) (b * b)]
      rw [← Int.add_assoc (a * a) (b * b) (-(2 * (a * b))), ← Int.sub_eq_add_neg (a := a * a + b * b) (b := 2 * (a * b))]
    rw [hL, hR]
    rw [Int.sub_eq_add_neg (a := a * a + b * b + 2 * (a * b)) (b := 4 * (a * b))]
    rw [Int.add_assoc (a * a + b * b) (2 * (a * b)) (-(4 * (a * b)))]
    have h24 : 2 * (a * b) + -(4 * (a * b)) = -(2 * (a * b)) := by
      have hm : 2 * (a * b) + -(4 * (a * b)) = 2 * (a * b) + (-4) * (a * b) := by
        rw [Int.neg_mul 4 (a * b)]
      rw [hm, ← Int.add_mul 2 (-4) (a * b)]
      have hc : (2 : Int) + -4 = -2 := by decide
      rw [hc, Int.neg_mul 2 (a * b)]
    rw [h24, ← Int.sub_eq_add_neg (a := a * a + b * b) (b := 2 * (a * b))]
  have hsq : 0 <= (a - b) * (a - b) := by
    cases Int.le_total 0 (a - b) with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -(a - b) := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  rw [← hdiff] at hsq
  exact Int.sub_nonneg.mp hsq

theorem maclaurin_eq_attained (a : Int) : 4 * (a * a) = (a + a) * (a + a) := by
  rw [← Int.two_mul a, Int.mul_assoc 2 a (2 * a)]
  have hm : a * (2 * a) = 2 * (a * a) := by
    rw [← Int.mul_assoc a 2 a, Int.mul_comm a 2, Int.mul_assoc 2 a a]
  rw [hm, ← Int.mul_assoc 2 2 (a * a)]
  rfl

theorem maclaurin_symm_pair (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem elementary_symm_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= a * b :=
  Int.mul_nonneg ha hb

theorem maclaurin_two_le_sum_sq (a b : Int) : 2 * (a * b) <= a * a + b * b := by
  have hdiff : (a * a + b * b) - 2 * (a * b) = (a - b) * (a - b) := by
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    rw [Int.sub_eq_add_neg (a := a * a - a * b) (b := a * b - b * b)]
    rw [Int.sub_eq_add_neg (a := a * b) (b := b * b), Int.neg_add (a := a * b) (b := -(b * b)), Int.neg_neg]
    rw [Int.sub_eq_add_neg (a := a * a) (b := a * b)]
    rw [← Int.add_assoc (a * a + -(a * b)) (-(a * b)) (b * b), Int.add_assoc (a * a) (-(a * b)) (-(a * b))]
    have h2n : -(a * b) + -(a * b) = -(2 * (a * b)) := by
      rw [← Int.neg_add (a := a * b) (b := a * b), ← Int.two_mul (a * b)]
    rw [h2n, Int.add_assoc (a * a) (-(2 * (a * b))) (b * b), Int.add_comm (-(2 * (a * b))) (b * b)]
    rw [← Int.add_assoc (a * a) (b * b) (-(2 * (a * b))), ← Int.sub_eq_add_neg (a := a * a + b * b) (b := 2 * (a * b))]
  have hsq : 0 <= (a - b) * (a - b) := by
    cases Int.le_total 0 (a - b) with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -(a - b) := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  rw [← hdiff] at hsq
  exact Int.sub_nonneg.mp hsq

theorem mcdiarmidDenom_pos {c1 c2 : Int} (hc : 0 < c1) : 0 < mcdiarmidDenom c1 c2 := by
  dsimp [mcdiarmidDenom]
  have h1 : 0 < c1 * c1 := Int.mul_pos hc hc
  have h2 : 0 <= c2 * c2 := by
    cases Int.le_total 0 c2 with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -c2 := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_pos_of_pos_of_nonneg h1 h2

theorem subsetSlack_le_total (m t : Nat) : subsetSlack m t <= m :=
  Nat.sub_le m t

theorem subsetSlack_complement {m t : Nat} (h : t <= m) : subsetSlack m t + t = m :=
  Nat.sub_add_cancel h

theorem chernoff_base_gt_one {z : Int} (h : 1 < z) : 0 < z - 1 :=
  Int.sub_pos.mpr h

theorem indicator_bound_product_nonneg {r1 r2 : Int} (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 * r2 := Int.mul_nonneg h1 h2

theorem bounded_degree_cap {deg dmax : Nat} (h1 : deg <= dmax) (h2 : dmax < dmax + 1) :
    deg < dmax + 1 := Nat.lt_of_le_of_lt h1 h2

theorem conductance_cut_volume_order {cut vol : Int} (hc : 0 <= cut) (hv : cut <= vol) :
    0 <= vol := Int.le_trans hc hv

theorem regular_host_total_degree (n d : Nat) : d <= n * d -> 0 <= n * d := fun _ => Nat.zero_le _

theorem cheeger_half_bound_pos {gap : Int} (h : 0 < gap) : 0 < 2 * gap :=
  Int.mul_pos (by decide) h

theorem maclaurin_mean_monotone_scale {s1 s2 m : Int} (hm : 0 < m) (hs : s1 <= s2) :
    m * s1 <= m * s2 := Int.mul_le_mul_of_nonneg_left hs (Int.le_of_lt hm)

theorem subsample_union_margin {a b tot : Nat} (ha : a <= tot) (hb : b <= tot) :
    a + b <= 2 * tot := by
  have hsum := Nat.add_le_add ha hb
  rw [← Nat.two_mul tot] at hsum
  exact hsum

theorem irregular_host_min_deg {dmin davg : Nat} (h : dmin <= davg) (hn : 0 < dmin) :
    0 < davg := Nat.lt_of_lt_of_le hn h

theorem expander_spectral_slack {lam1 lam2 : Int} (h : lam2 < lam1) : 0 < lam1 - lam2 :=
  Int.sub_pos.mpr h

theorem k33_cut_volume_check : 3 * 3 = (9 : Nat) /\ 1 <= (3 : Nat) := by
  decide

theorem mcdiarmid_exponent_pos {t : Int} (ht : 0 < t) : 0 < 2 * (t * t) :=
  Int.mul_pos (by decide) (Int.mul_pos ht ht)

end BoundedDegreeExpanderSampling
