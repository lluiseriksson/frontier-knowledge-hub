/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11606
  Oved & Wolf — Short Hops, Long Plans: JEPA World Models
  (20 theorems, Init-only).
-/

namespace ShortHopsJepaGronwallUnion

def gronStep (L e w : Nat) : Nat := L * e + w

def costSq2 (h1 h2 g1 g2 : Int) : Int :=
  (h1 - g1) * (h1 - g1) + (h2 - g2) * (h2 - g2)

def bernFailGap (delta scale : Nat) : Nat := scale - delta

theorem gronStep_zero_L (e w : Nat) : gronStep 0 e w = w := by
  unfold gronStep
  rw [Nat.zero_mul, Nat.zero_add]

theorem gronStep_unit_L (e w : Nat) : gronStep 1 e w = e + w := by
  unfold gronStep
  rw [Nat.one_mul]

theorem gronStep_zero_noise (L e : Nat) : gronStep L e 0 = L * e :=
  Nat.add_zero (L * e)

theorem gronStep_ge_noise (L e w : Nat) : w <= gronStep L e w :=
  Nat.le_add_left w (L * e)

theorem gronStep_ge_scaled (L e w : Nat) : L * e <= gronStep L e w :=
  Nat.le_add_right (L * e) w

theorem gronStep_mono_e {L e1 e2 w : Nat} (h : e1 <= e2) :
    gronStep L e1 w <= gronStep L e2 w :=
  Nat.add_le_add_right (Nat.mul_le_mul_left L h) w

theorem gronStep_mono_w {L e w1 w2 : Nat} (h : w1 <= w2) :
    gronStep L e w1 <= gronStep L e w2 :=
  Nat.add_le_add_left h (L * e)

theorem gronStep_mono_L {L1 L2 e w : Nat} (h : L1 <= L2) :
    gronStep L1 e w <= gronStep L2 e w :=
  Nat.add_le_add_right (Nat.mul_le_mul_right e h) w

theorem gronStep_two_steps_unit (e w : Nat) :
    gronStep 1 (gronStep 1 e w) w = e + 2 * w := by
  rw [gronStep_unit_L, gronStep_unit_L, Nat.add_assoc, <- Nat.two_mul w]

theorem jepa_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem costSq2_nonneg (h1 h2 g1 g2 : Int) : 0 <= costSq2 h1 h2 g1 g2 :=
  Int.add_nonneg (jepa_sq_nonneg _) (jepa_sq_nonneg _)

theorem costSq2_zero_goal (g1 g2 : Int) : costSq2 g1 g2 g1 g2 = 0 := by
  unfold costSq2
  rw [Int.sub_self g1, Int.sub_self g2, Int.mul_zero]
  rfl

theorem costSq2_symm (h1 h2 g1 g2 : Int) :
    costSq2 h1 h2 g1 g2 = costSq2 g1 g2 h1 h2 := by
  unfold costSq2
  have hx : (h1 - g1) * (h1 - g1) = (g1 - h1) * (g1 - h1) := by
    rw [<- Int.neg_sub g1 h1, Int.neg_mul_neg]
  have hy : (h2 - g2) * (h2 - g2) = (g2 - h2) * (g2 - h2) := by
    rw [<- Int.neg_sub g2 h2, Int.neg_mul_neg]
  rw [hx, hy]

theorem bernoulli_two_hops (s d : Int) :
    (s - d) * (s - d) = (s * s - 2 * s * d) + d * d := by
  rw [@Int.sub_eq_add_neg s d, Int.add_mul s (-d) (s + -d), @Int.mul_add s s (-d), @Int.mul_add (-d) s (-d)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul d d, Int.neg_neg]
  have hds : d * s = s * d := Int.mul_comm d s
  rw [hds, @Int.sub_eq_add_neg (s * s) (2 * s * d)]
  rw [Int.mul_assoc 2 s d, Int.two_mul (s * d), @Int.neg_add (s * d) (s * d)]
  rw [Int.add_assoc (s * s) (-(s * d)) (-(s * d) + d * d)]
  rw [<- Int.add_assoc (-(s * d)) (-(s * d)) (d * d)]
  rw [<- Int.add_assoc (s * s) (-(s * d) + -(s * d)) (d * d)]

theorem bernoulli_two_hops_ge {s d : Int} (_hs : 0 <= s) (_hd : 0 <= d) :
    s * s - 2 * s * d <= (s - d) * (s - d) := by
  rw [bernoulli_two_hops]
  have hnn : 0 <= d * d := jepa_sq_nonneg d
  have h := Int.add_le_add_left hnn (s * s - 2 * s * d)
  rw [Int.add_zero] at h
  exact h

theorem bernFailGap_le_scale (delta scale : Nat) : bernFailGap delta scale <= scale :=
  Nat.sub_le scale delta

theorem bernFailGap_zero_delta (scale : Nat) : bernFailGap 0 scale = scale :=
  Nat.sub_zero scale

theorem bernFailGap_anti {d1 d2 scale : Nat} (h : d1 <= d2) :
    bernFailGap d2 scale <= bernFailGap d1 scale :=
  Nat.sub_le_sub_left h scale

theorem gronStep_sample : gronStep 2 5 3 = 13 := rfl

theorem costSq2_sample : costSq2 4 5 1 1 = 25 := rfl

end ShortHopsJepaGronwallUnion
