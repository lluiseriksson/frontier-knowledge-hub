namespace LatentBackboneSparseMedian

def absI (x : Int) : Int := max x (-x)
def pairObj (lamW lamD b1 b2 c : Int) : Int :=
  lamW * absI c + lamD * (absI (b1 - c) + absI (b2 - c))
def deltaStar (b c : Int) : Int := b - c

private theorem abs_nonneg (x : Int) : 0 ≤ absI x := by
  dsimp [absI]
  cases Int.le_total 0 x with
  | inl h => exact Int.le_trans h (Int.le_max_left x (-x))
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    exact Int.le_trans hn (Int.le_max_right x (-x))

private theorem abs_zero_val : absI 0 = 0 := by decide

private theorem abs_neg_eq (x : Int) : absI (-x) = absI x := by
  dsimp [absI]
  rw [Int.neg_neg]
  cases Int.le_total x (-x) with
  | inl h => rw [Int.max_eq_right h, Int.max_eq_left h]
  | inr h => rw [Int.max_eq_left h, Int.max_eq_right h]

private theorem abs_triangle (x y : Int) : absI (x + y) ≤ absI x + absI y := by
  dsimp [absI]
  have hx1 : x ≤ max x (-x) := Int.le_max_left x (-x)
  have hx2 : -x ≤ max x (-x) := Int.le_max_right x (-x)
  have hy1 : y ≤ max y (-y) := Int.le_max_left y (-y)
  have hy2 : -y ≤ max y (-y) := Int.le_max_right y (-y)
  have hpos : x + y ≤ max x (-x) + max y (-y) := Int.add_le_add hx1 hy1
  have hneg : -(x + y) ≤ max x (-x) + max y (-y) := by
    rw [Int.neg_add]
    exact Int.add_le_add hx2 hy2
  cases Int.le_total (x + y) (-(x + y)) with
  | inl h => rw [Int.max_eq_right h]; exact hneg
  | inr h => rw [Int.max_eq_left h]; exact hpos

private theorem abs_sub_lower (b c : Int) : absI b - absI c ≤ absI (b - c) := by
  have heq : b = (b - c) + c := by
    have s1 : b - c = b + -c := Int.sub_eq_add_neg
    rw [s1, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  have ht : absI b ≤ absI (b - c) + absI c := by
    have h1 := abs_triangle (b - c) c
    rw [← heq] at h1
    exact h1
  have ha := Int.sub_le_sub_right ht (absI c)
  have s2 : absI (b - c) + absI c - absI c = absI (b - c) + absI c + -absI c := Int.sub_eq_add_neg
  rw [s2, Int.add_assoc, Int.add_right_neg, Int.add_zero] at ha
  exact ha

theorem thm01_backbone_delta_reconstruct (b c : Int) :
    c + deltaStar b c = b := by
  dsimp [deltaStar]
  have s1 : b - c = b + -c := Int.sub_eq_add_neg
  rw [s1, Int.add_comm c (b + -c), Int.add_assoc b (-c) c, Int.add_left_neg, Int.add_zero]

theorem thm02_pair_obj_nonneg (hw : 0 ≤ lamW) (hd : 0 ≤ lamD) (b1 b2 c : Int) :
    0 ≤ pairObj lamW lamD b1 b2 c := by
  dsimp [pairObj]
  exact Int.add_nonneg (Int.mul_nonneg hw (abs_nonneg c))
    (Int.mul_nonneg hd (Int.add_nonneg (abs_nonneg (b1 - c)) (abs_nonneg (b2 - c))))

theorem thm03_pair_obj_at_zero (lamW lamD b1 b2 : Int) :
    pairObj lamW lamD b1 b2 0 = lamD * (absI b1 + absI b2) := by
  dsimp [pairObj]
  rw [abs_zero_val, Int.mul_zero, Int.zero_add, Int.sub_zero, Int.sub_zero]

theorem thm04_shrinkage_margin_two_states (hw : 0 ≤ lamW) (hd : 0 ≤ lamD) (b1 b2 c : Int) :
    (lamW - 2 * lamD) * absI c + pairObj lamW lamD b1 b2 0 ≤ pairObj lamW lamD b1 b2 c := by
  have _ := hw
  rw [thm03_pair_obj_at_zero lamW lamD b1 b2]
  dsimp [pairObj]
  have t1 : absI b1 - absI c ≤ absI (b1 - c) := abs_sub_lower b1 c
  have t2 : absI b2 - absI c ≤ absI (b2 - c) := abs_sub_lower b2 c
  have ht := Int.add_le_add t1 t2
  have hs : (absI b1 - absI c) + (absI b2 - absI c) = (absI b1 + absI b2) - 2 * absI c := by
    have s1 : absI b1 - absI c = absI b1 + -absI c := Int.sub_eq_add_neg
    have s2 : absI b2 - absI c = absI b2 + -absI c := Int.sub_eq_add_neg
    have s3 : absI b1 + absI b2 - 2 * absI c = absI b1 + absI b2 + -(2 * absI c) := Int.sub_eq_add_neg
    have h2 : (2 : Int) = 1 + 1 := by decide
    have hm : 2 * absI c = absI c + absI c := by rw [h2, Int.add_mul, Int.one_mul]
    rw [s1, s2, s3, hm, Int.neg_add,
        Int.add_assoc (absI b1) (-absI c) (absI b2 + -absI c),
        ← Int.add_assoc (-absI c) (absI b2) (-absI c),
        Int.add_comm (-absI c) (absI b2),
        Int.add_assoc (absI b2) (-absI c) (-absI c),
        ← Int.add_assoc (absI b1) (absI b2) (-absI c + -absI c)]
  rw [hs] at ht
  have hm := Int.mul_le_mul_of_nonneg_left ht hd
  rw [Int.mul_sub] at hm
  have hrhs := Int.add_le_add_left hm (lamW * absI c)
  have hlhs : (lamW - 2 * lamD) * absI c + lamD * (absI b1 + absI b2) =
      lamW * absI c + (lamD * (absI b1 + absI b2) - lamD * (2 * absI c)) := by
    rw [Int.sub_mul]
    have h1 : lamD * (2 * absI c) = 2 * lamD * absI c := by
      rw [← Int.mul_assoc lamD 2 (absI c), Int.mul_comm lamD 2, Int.mul_assoc 2 lamD (absI c)]
    have s1 : lamW * absI c - 2 * lamD * absI c = lamW * absI c + -(2 * lamD * absI c) := Int.sub_eq_add_neg
    have s2 : lamD * (absI b1 + absI b2) - lamD * (2 * absI c) =
        lamD * (absI b1 + absI b2) + -(lamD * (2 * absI c)) := Int.sub_eq_add_neg
    rw [s1, s2, h1, Int.add_assoc (lamW * absI c) (-(2 * lamD * absI c)) (lamD * (absI b1 + absI b2)),
        Int.add_comm (-(2 * lamD * absI c)) (lamD * (absI b1 + absI b2)),
        ← Int.add_assoc]
  rw [hlhs]
  exact hrhs

theorem thm05_shrinkage_zero_optimal (hw : 2 * lamD ≤ lamW) (hd : 0 ≤ lamD) (b1 b2 c : Int) :
    pairObj lamW lamD b1 b2 0 ≤ pairObj lamW lamD b1 b2 c := by
  have hw0 : 0 ≤ lamW := Int.le_trans (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hd) hw
  have hmargin := thm04_shrinkage_margin_two_states hw0 hd b1 b2 c
  have hgap : 0 ≤ (lamW - 2 * lamD) * absI c :=
    Int.mul_nonneg (Int.sub_nonneg.mpr hw) (abs_nonneg c)
  have ha := Int.add_le_add_right hgap (pairObj lamW lamD b1 b2 0)
  rw [Int.zero_add] at ha
  exact Int.le_trans ha hmargin

theorem thm06_shrinkage_strict_unique (hw : 2 * lamD < lamW) (hd : 0 ≤ lamD)
    (b1 b2 c : Int) (hc : c ≠ 0) :
    pairObj lamW lamD b1 b2 0 < pairObj lamW lamD b1 b2 c := by
  have hw0 : 0 ≤ lamW := Int.le_trans (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hd) (Int.le_of_lt hw)
  have hmargin := thm04_shrinkage_margin_two_states hw0 hd b1 b2 c
  have hcpos : 0 < absI c := by
    dsimp [absI]
    cases Int.lt_trichotomy c 0 with
    | inl hn =>
      have hp : 0 < -c := Int.neg_pos.mpr hn
      exact Int.lt_of_lt_of_le hp (Int.le_max_right c (-c))
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hc hz)
      | inr hp => exact Int.lt_of_lt_of_le hp (Int.le_max_left c (-c))
  have hpos := Int.mul_pos (Int.sub_pos.mpr hw) hcpos
  have ha := Int.add_lt_add_right hpos (pairObj lamW lamD b1 b2 0)
  rw [Int.zero_add] at ha
  exact Int.lt_of_lt_of_le ha hmargin

theorem thm07_pair_obj_even_flip (lamW lamD b1 b2 c : Int) :
    pairObj lamW lamD (-b1) (-b2) (-c) = pairObj lamW lamD b1 b2 c := by
  dsimp [pairObj]
  have e1 : -b1 - -c = -(b1 - c) := by
    have s1 : -b1 - -c = -b1 + -(-c) := Int.sub_eq_add_neg
    have s2 : b1 - c = b1 + -c := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add]
  have e2 : -b2 - -c = -(b2 - c) := by
    have s1 : -b2 - -c = -b2 + -(-c) := Int.sub_eq_add_neg
    have s2 : b2 - c = b2 + -c := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add]
  rw [abs_neg_eq c, e1, e2, abs_neg_eq (b1 - c), abs_neg_eq (b2 - c)]

theorem thm08_pair_obj_monotone_lamW (hw : w1 ≤ w2) (lamD b1 b2 c : Int) :
    pairObj w1 lamD b1 b2 c ≤ pairObj w2 lamD b1 b2 c := by
  dsimp [pairObj]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right hw (abs_nonneg c))
    (lamD * (absI (b1 - c) + absI (b2 - c)))

theorem thm09_pair_obj_monotone_lamD (lamW b1 b2 c : Int) (hd : d1 ≤ d2) :
    pairObj lamW d1 b1 b2 c ≤ pairObj lamW d2 b1 b2 c := by
  dsimp [pairObj]
  exact Int.add_le_add_left
    (Int.mul_le_mul_of_nonneg_right hd (Int.add_nonneg (abs_nonneg (b1 - c)) (abs_nonneg (b2 - c))))
    (lamW * absI c)

theorem thm10_pair_obj_state_symm (lamW lamD b1 b2 c : Int) :
    pairObj lamW lamD b1 b2 c = pairObj lamW lamD b2 b1 c := by
  dsimp [pairObj]
  rw [Int.add_comm (absI (b1 - c)) (absI (b2 - c))]

theorem thm11_delta_zero_iff_shared (b : Int) : deltaStar b b = 0 := by
  dsimp [deltaStar]; exact Int.sub_self b

theorem thm12_delta_at_zero_backbone (b : Int) : deltaStar b 0 = b := by
  dsimp [deltaStar]; exact Int.sub_zero b

theorem thm13_state_sum_reconstruct (b1 b2 c : Int) :
    deltaStar b1 c + deltaStar b2 c + 2 * c = b1 + b2 := by
  dsimp [deltaStar]
  have s1 : b1 - c = b1 + -c := Int.sub_eq_add_neg
  have s2 : b2 - c = b2 + -c := Int.sub_eq_add_neg
  have h2 : (2 : Int) = 1 + 1 := by decide
  have hm : 2 * c = c + c := by rw [h2, Int.add_mul, Int.one_mul]
  rw [s1, s2, hm,
      Int.add_assoc (b1 + -c) (b2 + -c) (c + c),
      ← Int.add_assoc (b2 + -c) c c,
      Int.add_assoc b2 (-c) c, Int.add_left_neg, Int.add_zero,
      Int.add_comm b2 c, ← Int.add_assoc (b1 + -c) c b2,
      Int.add_assoc b1 (-c) c, Int.add_left_neg, Int.add_zero]

theorem thm14_abs_self_eq_abs_neg (x : Int) : absI x = absI (-x) :=
  (abs_neg_eq x).symm

theorem thm15_abs_idempotent_zero : absI (absI 0) = 0 := by decide

theorem thm16_delta_antisymm (b1 b2 : Int) :
    deltaStar b1 b2 = -deltaStar b2 b1 := by
  dsimp [deltaStar]
  have s1 : b1 - b2 = b1 + -b2 := Int.sub_eq_add_neg
  have s2 : b2 - b1 = b2 + -b1 := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm b1 (-b2)]

theorem thm17_abs_even_delta (b1 b2 : Int) :
    absI (deltaStar b1 b2) = absI (deltaStar b2 b1) := by
  rw [thm16_delta_antisymm b1 b2, abs_neg_eq (deltaStar b2 b1)]

theorem thm18_zero_penalty_eq_abs_sum (lamD b1 b2 c : Int) :
    pairObj 0 lamD b1 b2 c = lamD * (absI (b1 - c) + absI (b2 - c)) := by
  dsimp [pairObj]
  rw [Int.zero_mul, Int.zero_add]

theorem thm19_midpoint_pair_bound (b1 b2 c : Int) :
    absI (b1 - b2) ≤ absI (b1 - c) + absI (b2 - c) := by
  have heq : b1 - b2 = (b1 - c) + (c - b2) := by
    have s1 : b1 - b2 = b1 + -b2 := Int.sub_eq_add_neg
    have s2 : b1 - c = b1 + -c := Int.sub_eq_add_neg
    have s3 : c - b2 = c + -b2 := Int.sub_eq_add_neg
    rw [s1, s2, s3, Int.add_assoc b1 (-c) (c + -b2), ← Int.add_assoc (-c) c (-b2),
        Int.add_left_neg, Int.zero_add]
  have hflip : absI (c - b2) = absI (b2 - c) := by
    have e : c - b2 = -(b2 - c) := by
      have s1 : c - b2 = c + -b2 := Int.sub_eq_add_neg
      have s2 : b2 - c = b2 + -c := Int.sub_eq_add_neg
      rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-b2) c]
    rw [e, abs_neg_eq (b2 - c)]
  have ht := abs_triangle (b1 - c) (c - b2)
  rw [← heq, hflip] at ht
  exact ht

theorem thm20_median_exact_attainment (b1 b2 : Int) (h : b1 ≤ b2) :
    absI (b1 - b1) + absI (b2 - b1) = b2 - b1 := by
  rw [Int.sub_self, abs_zero_val, Int.zero_add]
  dsimp [absI]
  have hp : 0 ≤ b2 - b1 := Int.sub_nonneg.mpr h
  have hn : -(b2 - b1) ≤ b2 - b1 := Int.le_trans (Int.neg_nonpos_of_nonneg hp) hp
  exact Int.max_eq_left hn

end LatentBackboneSparseMedian
