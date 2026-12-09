-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace PrefillFfnFlopsSavings

def prefillSlimCost (p omega dff s r : Int) : Int :=
  (p - omega) * dff * r + omega * dff * s

def prefillFullCost (p dff s : Int) : Int :=
  p * dff * s

def savingsNumerator (p omega s r : Int) : Int :=
  (p - omega) * (s - r)

theorem cost_identity (p omega dff s r : Int) :
    prefillFullCost p dff s - prefillSlimCost p omega dff s r =
      dff * savingsNumerator p omega s r := by
  unfold prefillFullCost prefillSlimCost savingsNumerator

  have cancel_sub_right : ∀ x y z : Int, (x + y) - (z + y) = x - z := by
    intro x y z
    have a1 : (x + y) - (z + y) = (x + y) + -(z + y) := Int.sub_eq_add_neg
    have a2 : x - z = x + -z := Int.sub_eq_add_neg
    have a3 : -(z + y) = -z + -y := Int.neg_add
    rw [a1, a2, a3, Int.add_assoc, Int.add_left_comm y (-z) (-y),
      Int.add_right_neg, Int.add_zero]

  have hs1 : p * dff * s = (p - omega) * dff * s + omega * dff * s := by
    have ha : p - omega = p + -omega := Int.sub_eq_add_neg
    rw [ha, Int.add_mul, Int.add_mul, Int.neg_mul, Int.neg_mul, Int.add_assoc,
      Int.add_left_neg, Int.add_zero]
  rw [hs1, cancel_sub_right ((p - omega) * dff * s) (omega * dff * s) ((p - omega) * dff * r),
    ← Int.mul_sub]
  simp only [Int.mul_assoc, Int.mul_comm]

theorem savings_zero_when_full_kept (p omega s : Int) :
    savingsNumerator p omega s s = 0 := by
  unfold savingsNumerator
  rw [Int.sub_self, Int.mul_zero]

theorem savings_zero_when_overhead_equals_prefill (p s r : Int) :
    savingsNumerator p p s r = 0 := by
  unfold savingsNumerator
  rw [Int.sub_self, Int.zero_mul]

theorem savings_nonneg (p omega s r : Int) (hp : omega <= p) (hr : r <= s) :
    0 <= savingsNumerator p omega s r := by
  unfold savingsNumerator
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hp) (Int.sub_nonneg.mpr hr)

theorem savings_monotone_in_sparsity (p omega s r1 r2 : Int)
    (hp : omega <= p) (hr : r1 <= r2) :
    savingsNumerator p omega s r2 <= savingsNumerator p omega s r1 := by
  unfold savingsNumerator
  have hp0 : 0 <= p - omega := Int.sub_nonneg.mpr hp
  have ha : s - r2 = s + -r2 := Int.sub_eq_add_neg
  have hb : s - r1 = s + -r1 := Int.sub_eq_add_neg
  have hd : s - r2 <= s - r1 := by
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg hr) s
  exact Int.mul_le_mul_of_nonneg_left hd hp0

theorem savings_monotone_in_prefill (p1 p2 omega s r : Int)
    (hp : p1 <= p2) (hr : r <= s) :
    savingsNumerator p1 omega s r <= savingsNumerator p2 omega s r := by
  unfold savingsNumerator
  have hs0 : 0 <= s - r := Int.sub_nonneg.mpr hr
  have ha : p1 - omega = p1 + -omega := Int.sub_eq_add_neg
  have hb : p2 - omega = p2 + -omega := Int.sub_eq_add_neg
  have hd : p1 - omega <= p2 - omega := by
    rw [ha, hb]
    exact Int.add_le_add_right hp (-omega)
  exact Int.mul_le_mul_of_nonneg_right hd hs0

theorem slim_le_full (p omega dff s r : Int)
    (hd : 0 <= dff) (hp : omega <= p) (hr : r <= s) :
    prefillSlimCost p omega dff s r <= prefillFullCost p dff s := by
  have hdiff : prefillFullCost p dff s - prefillSlimCost p omega dff s r =
      dff * savingsNumerator p omega s r := cost_identity p omega dff s r
  have hnonneg : 0 <= dff * savingsNumerator p omega s r :=
    Int.mul_nonneg hd (savings_nonneg p omega s r hp hr)
  rw [← hdiff] at hnonneg
  exact Int.sub_nonneg.mp hnonneg

def adaptivePenaltyNum (r1 r2 l rhobar : Int) : Int :=
  (r1 + r2 - l * rhobar) * (r1 + r2 - l * rhobar)

theorem adaptive_penalty_nonneg (r1 r2 l rhobar : Int) :
    0 <= adaptivePenaltyNum r1 r2 l rhobar := by
  unfold adaptivePenaltyNum

  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn

  exact sq_nonneg (r1 + r2 - l * rhobar)

theorem adaptive_penalty_zero_exact (r1 r2 l rhobar : Int)
    (h : r1 + r2 = l * rhobar) :
    adaptivePenaltyNum r1 r2 l rhobar = 0 := by
  unfold adaptivePenaltyNum
  rw [h, Int.sub_self, Int.mul_zero]

def uniformPenaltyNum (r1 r2 u : Int) : Int :=
  (r1 - u) * (r1 - u) + (r2 - u) * (r2 - u)

theorem uniform_penalty_nonneg (r1 r2 u : Int) :
    0 <= uniformPenaltyNum r1 r2 u := by
  unfold uniformPenaltyNum

  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn

  exact Int.add_nonneg (sq_nonneg (r1 - u)) (sq_nonneg (r2 - u))

theorem uniform_penalty_zero_when_equal (u : Int) :
    uniformPenaltyNum u u u = 0 := by
  unfold uniformPenaltyNum
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem uniform_ge_half_adaptive_2 (r1 r2 u : Int) :
    (r1 + r2 - 2 * u) * (r1 + r2 - 2 * u) <= 2 * uniformPenaltyNum r1 r2 u := by
  unfold uniformPenaltyNum

  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn

  have cancel_sub_right : ∀ x y z : Int, (x + y) - (z + y) = x - z := by
    intro x y z
    have a1 : (x + y) - (z + y) = (x + y) + -(z + y) := Int.sub_eq_add_neg
    have a2 : x - z = x + -z := Int.sub_eq_add_neg
    have a3 : -(z + y) = -z + -y := Int.neg_add
    rw [a1, a2, a3, Int.add_assoc, Int.add_left_comm y (-z) (-y),
      Int.add_right_neg, Int.add_zero]

  have quad_two_diff : ∀ a b : Int,
      2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    intro a b
    have hL : 2 * (a * a + b * b) = a * a + b * b + (a * a + b * b) :=
      Int.two_mul (a * a + b * b)
    have hM : (a + b) * (a + b) = a * a + b * b + (a * b + a * b) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
      simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    have hR : (a - b) * (a - b) = a * a + b * b - (a * b + a * b) := by
      have s : a - b = a + -b := Int.sub_eq_add_neg
      have hsq : (-b) * (-b) = b * b := Int.neg_mul_neg b b
      rw [s, Int.add_mul, Int.mul_add, Int.mul_add, hsq, Int.neg_mul, Int.mul_neg, Int.mul_comm b a]
      have sa : a * a + b * b - (a * b + a * b) = a * a + b * b + -(a * b + a * b) := Int.sub_eq_add_neg
      have na : -(a * b + a * b) = -(a * b) + -(a * b) := Int.neg_add
      rw [sa, na]
      simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    rw [hL, hM, hR]
    have hs1 : ((a * a + b * b) + (a * a + b * b)) - (a * a + b * b + (a * b + a * b)) =
        (a * a + b * b + (a * a + b * b)) - ((a * b + a * b) + (a * a + b * b)) := by
      simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    rw [hs1]
    exact cancel_sub_right (a * a + b * b) (a * a + b * b) (a * b + a * b)
  have ha : (r1 - u) + (r2 - u) = r1 + r2 - 2 * u := by
    have s1 : r1 - u = r1 + -u := Int.sub_eq_add_neg
    have s2 : r2 - u = r2 + -u := Int.sub_eq_add_neg
    have s3 : r1 + r2 - 2 * u = r1 + r2 + -(2 * u) := Int.sub_eq_add_neg
    have s4 : -(2 * u) = -u + -u := by rw [Int.two_mul, Int.neg_add]
    rw [s1, s2, s3, s4]
    simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  have hb : (r1 - u) - (r2 - u) = r1 - r2 := by
    have s1 : r1 - u = r1 + -u := Int.sub_eq_add_neg
    have s2 : r2 - u = r2 + -u := Int.sub_eq_add_neg
    rw [s1, s2]
    exact cancel_sub_right r1 (-u) r2
  have hq := quad_two_diff (r1 - u) (r2 - u)
  rw [ha, hb] at hq
  exact Int.sub_nonneg.mp (by rw [hq]; exact sq_nonneg (r1 - r2))

theorem sum_layers_linearity (d1 d2 p omega : Int) :
    prefillFullCost p (d1 + d2) 1 - prefillSlimCost p omega (d1 + d2) 1 0 =
      (p - omega) * d1 + (p - omega) * d2 := by
  have hc := cost_identity p omega (d1 + d2) 1 0
  unfold savingsNumerator at hc
  have hsr : (1 : Int) - 0 = 1 := by decide
  rw [hc, hsr, Int.mul_one, Int.add_mul, Int.mul_comm d1 (p - omega), Int.mul_comm d2 (p - omega)]

theorem layer_additivity_slim (p omega d1 d2 s r : Int) :
    prefillSlimCost p omega (d1 + d2) s r =
      prefillSlimCost p omega d1 s r + prefillSlimCost p omega d2 s r := by
  unfold prefillSlimCost
  simp only [Int.add_mul, Int.mul_add, Int.add_assoc, Int.add_left_comm, Int.add_comm]

theorem layer_additivity_full (p d1 d2 s : Int) :
    prefillFullCost p (d1 + d2) s =
      prefillFullCost p d1 s + prefillFullCost p d2 s := by
  unfold prefillFullCost
  simp only [Int.add_mul, Int.mul_add]

theorem zero_overhead_slim_cost (p dff s r : Int) :
    prefillSlimCost p 0 dff s r = p * dff * r := by
  unfold prefillSlimCost
  rw [Int.sub_zero, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem full_overhead_slim_cost (p dff s r : Int) :
    prefillSlimCost p p dff s r = prefillFullCost p dff s := by
  unfold prefillSlimCost prefillFullCost
  rw [Int.sub_self, Int.zero_mul, Int.zero_mul, Int.zero_add]

theorem dual_layer_savings_sum (p omega d1 d2 s r1 r2 : Int) :
    (prefillFullCost p d1 s - prefillSlimCost p omega d1 s r1) +
      (prefillFullCost p d2 s - prefillSlimCost p omega d2 s r2) =
      d1 * savingsNumerator p omega s r1 + d2 * savingsNumerator p omega s r2 := by
  rw [cost_identity p omega d1 s r1, cost_identity p omega d2 s r2]

theorem net_token_overhead_split (p omega s r : Int) :
    savingsNumerator p omega s r = p * (s - r) - omega * (s - r) := by
  unfold savingsNumerator
  exact Int.sub_mul p omega (s - r)

theorem concrete_prefill_2048_check :
    savingsNumerator 2048 128 4 1 = 5760 := by
  decide

end PrefillFfnFlopsSavings
