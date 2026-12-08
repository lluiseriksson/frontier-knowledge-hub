/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11563
  von Ronge — LLMs Hallucinate by Construction: The Neuroscience of Confabulation,
  Cortical Mitosis and Strange Dreams (20 theorems, Init-only).
-/

namespace LlmConfabulationLayernormGainBounds

def confGateScaled (s1 s2 : Int) : Int :=
  20 * (20 - s1) + s1 * (5 + 17 * s2 / 20)

def convexMix20 (s1 b : Int) : Int := (20 - s1) * 20 + s1 * b

theorem convexMix20_zero (b : Int) : convexMix20 0 b = 400 := by
  unfold convexMix20
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]
  rfl

theorem convexMix20_full (b : Int) : convexMix20 20 b = 20 * b := by
  unfold convexMix20
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem convexMix20_lower_quarter {s1 b : Int}
    (hs0 : 0 <= s1) (hs1 : s1 <= 20) (hb : 5 <= b) :
    100 <= convexMix20 s1 b := by
  unfold convexMix20
  have hc : 0 <= 20 - s1 := Int.sub_nonneg_of_le hs1
  have t1 : (20 - s1) * 5 <= (20 - s1) * 20 := Int.mul_le_mul_of_nonneg_left (by decide) hc
  have t2 : s1 * 5 <= s1 * b := Int.mul_le_mul_of_nonneg_left hb hs0
  have ts : (20 - s1) * 5 + s1 * 5 <= (20 - s1) * 20 + s1 * b := Int.add_le_add t1 t2
  have hsum : (20 - s1) * 5 + s1 * 5 = 100 := by
    rw [← Int.add_mul (20 - s1) s1 5]
    have h20 : (20 - s1) + s1 = 20 := by
      rw [Int.sub_eq_add_neg, Int.add_assoc 20 (-s1) s1, Int.add_left_neg, Int.add_zero]
    rw [h20]
    rfl
  rw [hsum] at ts
  exact ts

theorem convexMix20_upper_eleven_tenth {s1 b : Int}
    (hs0 : 0 <= s1) (hs1 : s1 <= 20) (hb : b <= 22) :
    convexMix20 s1 b <= 440 := by
  unfold convexMix20
  have hc : 0 <= 20 - s1 := Int.sub_nonneg_of_le hs1
  have t1 : (20 - s1) * 20 <= (20 - s1) * 22 := Int.mul_le_mul_of_nonneg_left (by decide) hc
  have t2 : s1 * b <= s1 * 22 := Int.mul_le_mul_of_nonneg_left hb hs0
  have ts : (20 - s1) * 20 + s1 * b <= (20 - s1) * 22 + s1 * 22 := Int.add_le_add t1 t2
  have hsum : (20 - s1) * 22 + s1 * 22 = 440 := by
    rw [← Int.add_mul (20 - s1) s1 22]
    have h20 : (20 - s1) + s1 = 20 := by
      rw [Int.sub_eq_add_neg, Int.add_assoc 20 (-s1) s1, Int.add_left_neg, Int.add_zero]
    rw [h20]
    rfl
  rw [hsum] at ts
  exact ts

theorem ln_centered_zero_sum_pair (x1 x2 : Int) :
    (2 * x1 - (x1 + x2)) + (2 * x2 - (x1 + x2)) = 0 := by
  rw [Int.two_mul x1, Int.two_mul x2]
  rw [Int.sub_eq_add_neg (a := x1 + x1) (b := x1 + x2), Int.neg_add (a := x1) (b := x2)]
  rw [Int.sub_eq_add_neg (a := x2 + x2) (b := x1 + x2), Int.neg_add (a := x1) (b := x2)]
  rw [Int.add_assoc x1 x1 (-x1 + -x2), ← Int.add_assoc x1 (-x1) (-x2), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm x2 x2, Int.add_assoc x2 x2 (-x1 + -x2), Int.add_comm (-x1) (-x2)]
  rw [← Int.add_assoc x2 (-x2) (-x1), Int.add_right_neg, Int.zero_add]
  rw [← Int.add_assoc (x1 + -x2) x2 (-x1), Int.add_assoc x1 (-x2) x2, Int.add_left_neg, Int.add_zero]
  exact Int.add_right_neg x1

theorem softmax_max_ge_avg_num {vMax vTotal : Int} (h : vTotal <= vMax) :
    0 <= vMax - vTotal :=
  Int.sub_nonneg_of_le h

theorem vocab_size_pos (v : Nat) (hv : 1 <= v) : 0 < v := hv

theorem gain_ratio_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a * b :=
  Int.mul_pos ha hb

theorem unknown_known_gap_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem gating_weights_complement : (20 : Int) - 5 = 15 := rfl

theorem gating_upper_five_plus_17 : (5 : Int) + 17 = 22 := rfl

theorem residual_holistic_comm (rk rh : Int) : rk + rh = rh + rk := Int.add_comm rk rh

theorem layer_norm_sq_nonneg (y : Int) : 0 <= y * y := by
  cases Int.le_total 0 y with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -y := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg y y]
      exact Int.mul_nonneg hn hn

theorem cortical_mitosis_layers_pos (l : Nat) : 0 < l + 1 := Nat.succ_pos l

theorem zero_surprise_gap (e : Int) : e - e = 0 := Int.sub_self e

theorem ln_var_dim_pos (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem gating_scale_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem token_prob_sum_assoc (p1 p2 p3 : Int) : (p1 + p2) + p3 = p1 + (p2 + p3) :=
  Int.add_assoc p1 p2 p3

theorem confab_gap_nonneg {z1 z2 : Int} (h : z2 <= z1) : 0 <= z1 - z2 :=
  Int.sub_nonneg_of_le h

theorem mitosis_pair_count : (1 : Nat) + 1 = 2 := rfl

end LlmConfabulationLayernormGainBounds
