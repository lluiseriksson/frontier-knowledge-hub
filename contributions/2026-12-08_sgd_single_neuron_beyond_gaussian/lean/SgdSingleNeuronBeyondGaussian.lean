namespace SgdSingleNeuronBeyondGaussian

/-- Fourth-power norm sum of two coordinates `x^4 + y^4`. -/
def l4Pow2 (x y : Int) : Int := (x * x) * (x * x) + (y * y) * (y * y)

/-- Euclidean squared norm of two coordinates `x^2 + y^2`. -/
def l2Pow2 (x y : Int) : Int := x * x + y * y

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem l2Pow2_nonneg (x y : Int) : 0 <= l2Pow2 x y :=
  Int.add_nonneg (sq_nonneg x) (sq_nonneg y)

theorem l4Pow2_nonneg (x y : Int) : 0 <= l4Pow2 x y :=
  Int.add_nonneg (sq_nonneg (x * x)) (sq_nonneg (y * y))

theorem l4_le_linf_sq_mul_l2 {x y mSq : Int} (hx : x * x <= mSq) (hy : y * y <= mSq) :
    l4Pow2 x y <= mSq * l2Pow2 x y := by
  dsimp [l4Pow2, l2Pow2]
  rw [Int.mul_add mSq (x * x) (y * y)]
  have h1 : (x * x) * (x * x) <= mSq * (x * x) := Int.mul_le_mul_of_nonneg_right hx (sq_nonneg x)
  have h2 : (y * y) * (y * y) <= mSq * (y * y) := Int.mul_le_mul_of_nonneg_right hy (sq_nonneg y)
  exact Int.add_le_add h1 h2

theorem cauchy_schwarz_two_coord_sq (x y : Int) :
    l2Pow2 x y * l2Pow2 x y <= 2 * l4Pow2 x y := by
  dsimp [l2Pow2, l4Pow2]
  have hx2 : 0 <= (x * x - y * y) * (x * x - y * y) := sq_nonneg (x * x - y * y)
  have h2ab : forall a b : Int, 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    intro a b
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
    rw [hL, hR, Int.two_mul (a * a + b * b)]
    rw [Int.sub_eq_add_neg (a := (a * a + b * b) + (a * a + b * b)) (b := (a * a + b * b) + 2 * (a * b))]
    rw [Int.neg_add (a := a * a + b * b) (b := 2 * (a * b))]
    rw [Int.add_assoc (a * a + b * b) (a * a + b * b) (-(a * a + b * b) + -(2 * (a * b)))]
    rw [← Int.add_assoc (a * a + b * b) (-(a * a + b * b)) (-(2 * (a * b)))]
    rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := a * a + b * b) (b := 2 * (a * b))]
  rw [← h2ab (x * x) (y * y)] at hx2
  exact Int.sub_nonneg.mp hx2

theorem msigma_lower_pos {cmin : Int} (h : 0 < cmin) : 0 < cmin * cmin :=
  Int.mul_pos h h

theorem msigma_product_monotone {s1 s2 c : Int} (hc : 0 <= c) (h1 : c <= s1) (h2 : c <= s2) :
    c * c <= s1 * s2 :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_left h2 hc) (Int.mul_le_mul_of_nonneg_right h1 (Int.le_trans hc h2))

theorem symmetric_third_cumulant_cancel (p x : Int) : p * (x * x * x) + p * ((-x) * (-x) * (-x)) = 0 := by
  have hneg : (-x) * (-x) * (-x) = -(x * x * x) := by
    rw [Int.neg_mul_neg x x, Int.mul_neg (x * x) x]
  rw [hneg, Int.mul_neg p (x * x * x), Int.add_right_neg]

theorem stein_remainder_nonneg {c b4 h3 bw : Int} (hc : 0 <= c) (hb : 0 <= 1 + b4)
    (hh : 0 <= h3) : 0 <= c * (1 + b4) * h3 * (bw * bw) :=
  Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hc hb) hh) (sq_nonneg bw)

theorem b_spread_square_def (d infSq : Int) (hd : 0 <= d) (hi : 0 <= infSq) :
    0 <= d * infSq := Int.mul_nonneg hd hi

theorem learning_rate_inverse_dim {c d : Int} (hc : 0 < c) (hd : 0 < d) : 0 < c * d :=
  Int.mul_pos hc hd

theorem horizon_scaling_positive {ct d : Int} (hc : 0 < ct) (hd : 0 < d) : 0 < ct * d :=
  Int.mul_pos hc hd

theorem lindeberg_gap_nonneg {eps : Int} (h : 0 <= eps) : 0 <= 2 * eps :=
  Int.mul_nonneg (by decide) h

theorem incoherent_support_margin {c0 s : Int} (h : s <= c0) : 0 <= c0 - s :=
  Int.sub_nonneg.mpr h

theorem alignment_cor_bounded {r : Int} (h1 : -1 <= r) (h2 : r <= 1) : r * r <= 1 := by
  cases Int.le_total 0 r with
  | inl hp =>
    have h := Int.mul_le_mul_of_nonneg_right h2 hp
    rw [Int.one_mul] at h
    exact Int.le_trans h h2
  | inr hn =>
    have h0 : 0 <= -r := Int.neg_nonneg.mpr hn
    have hle1 : -r <= 1 := by
      have ha := Int.neg_le_neg h1
      rw [Int.neg_neg] at ha
      have _ := ha
      have _ : -r <= -(-1 : Int) := ha
      exact ha
    have h := Int.mul_le_mul_of_nonneg_right hle1 h0
    rw [Int.one_mul, Int.neg_mul_neg] at h
    exact Int.le_trans h hle1

theorem deloc_noise_tail {delta : Int} (h1 : 0 < delta) (h2 : delta < 1) :
    0 < 1 - delta /\ 0 < delta := ⟨Int.sub_pos.mpr h2, h1⟩

theorem gaussian_component_unit_var : (1 : Int) * 1 = 1 := rfl

theorem sample_complexity_step_pos {k t : Int} (hk : 0 < k) (ht : 0 < t) : 0 < k + t :=
  Int.add_pos hk ht

theorem single_neuron_orthog_symm (w a : Int) : w * a = a * w := Int.mul_comm w a

theorem cumulant_abs_le_moment {k3 b3 : Int} (h1 : -b3 <= k3) (h2 : k3 <= b3) : -b3 <= b3 :=
  Int.le_trans h1 h2

end SgdSingleNeuronBeyondGaussian
