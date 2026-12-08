namespace AkhmetievLinkInvariant

def tripleLinkingProd (l12 l23 l31 : Int) : Int := l12 * l23 * l31

def innerLinkShift (l12 l23 l31 : Int) : Int :=
  l12 * l31 + l23 * l12 + l31 * l23

def mlScaled12 (l12 l23 l31 mu lkGG : Int) : Int :=
  3 * l12 * l23 * l31 * (2 * mu - innerLinkShift l12 l23 l31) * (2 * mu - innerLinkShift l12 l23 l31)
    - 4 * l12 * l23 * l31 * ((l31 * l12) ^ 2 + (l23 * l12) ^ 2 + (l31 * l23) ^ 2)
    - 3 * lkGG

theorem triple_prod_cyclic (l12 l23 l31 : Int) :
    tripleLinkingProd l12 l23 l31 = tripleLinkingProd l23 l31 l12 := by
  unfold tripleLinkingProd
  rw [Int.mul_assoc l12 l23 l31, Int.mul_comm l12 (l23 * l31), Int.mul_assoc l23 l31 l12]

theorem inner_shift_cyclic (l12 l23 l31 : Int) :
    innerLinkShift l12 l23 l31 = innerLinkShift l23 l31 l12 := by
  unfold innerLinkShift
  rw [Int.mul_comm l23 l12, Int.mul_comm l31 l23, Int.mul_comm l12 l31]
  rw [Int.add_assoc (l31 * l12) (l12 * l23) (l23 * l31)]
  rw [Int.add_comm (l31 * l12) (l12 * l23 + l23 * l31)]

theorem inner_shift_swap_12 (l12 l23 l31 : Int) :
    innerLinkShift l12 l23 l31 = innerLinkShift l12 l31 l23 := by
  unfold innerLinkShift
  rw [Int.add_assoc (l12 * l31) (l23 * l12) (l31 * l23), Int.mul_comm l23 l12]
  rw [Int.mul_comm l31 l23]
  rw [Int.add_comm (l12 * l31) (l12 * l23 + l23 * l31)]
  rw [Int.add_assoc (l12 * l23) (l23 * l31) (l12 * l31)]
  rw [Int.add_comm (l23 * l31) (l12 * l31), ← Int.add_assoc (l12 * l23) (l12 * l31) (l23 * l31)]
  rw [Int.mul_comm l12 l31, Int.mul_comm l23 l31]

theorem sato_levine_l12_zero (l23 l31 mu lkGG : Int) :
    mlScaled12 0 l23 l31 mu lkGG = -3 * lkGG := by
  unfold mlScaled12
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.zero_mul]
  rw [Int.mul_zero 4, Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.sub_zero, Int.zero_sub]
  rw [← Int.neg_mul 3 lkGG]

theorem borromean_ml_scaled (mu lkGG : Int) :
    mlScaled12 0 0 0 mu lkGG = -3 * lkGG :=
  sato_levine_l12_zero 0 0 mu lkGG

theorem borromean_trivial_zero : mlScaled12 0 0 0 1 0 = 0 := by rfl

theorem sample_123_4_8_exact : mlScaled12 1 2 3 4 8 = -1038 := by decide

theorem denom_lcm_3_4 : (3 : Nat) * 4 = 12 := by rfl

theorem triple_prod_neg_1_2_3 : tripleLinkingProd (-1) 2 3 = -6 := by decide

theorem inner_shift_neg_1_2_3 : innerLinkShift (-1) 2 3 = 1 := by decide

theorem ml_negation_symmetry_sign (a b c : Int) :
    tripleLinkingProd (-a) (-b) c = tripleLinkingProd a b c := by
  unfold tripleLinkingProd
  rw [Int.neg_mul_neg a b]

theorem s3_order_eq_6 : (3 : Nat) * 2 * 1 = 6 := by rfl

theorem link_symm_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem hopf_pushoff_zero_check : mlScaled12 1 0 0 0 0 = 0 := by rfl

theorem sato_levine_4beta_scale (l13 l23 beta : Int) :
    (-3 : Int) * (4 * (l13 * l13) * (l23 * l23) * beta) =
      (-12 : Int) * ((l13 * l13) * (l23 * l23) * beta) := by
  have h34 : (-3 : Int) * 4 = -12 := rfl
  rw [Int.mul_assoc 4 (l13 * l13) _, Int.mul_assoc 4 ((l13 * l13) * (l23 * l23)) beta]
  rw [← Int.mul_assoc (-3) 4 _, h34]

theorem lk_3comp_degree_sum : (2 : Nat) + 2 + 2 = 6 := by rfl

theorem cube_sum_nonneg (a b c : Int) :
    0 ≤ a * a + b * b + c * c := by
  have h1 : 0 ≤ a * a := by
    cases Int.le_total 0 a with
    | inl ha => exact Int.mul_nonneg ha ha
    | inr ha =>
      have ha' : 0 ≤ -a := by rw [← Int.zero_sub a]; exact Int.sub_nonneg.mpr ha
      rw [← Int.neg_mul_neg a a]; exact Int.mul_nonneg ha' ha'
  have h2 : 0 ≤ b * b := by
    cases Int.le_total 0 b with
    | inl hb => exact Int.mul_nonneg hb hb
    | inr hb =>
      have hb' : 0 ≤ -b := by rw [← Int.zero_sub b]; exact Int.sub_nonneg.mpr hb
      rw [← Int.neg_mul_neg b b]; exact Int.mul_nonneg hb' hb'
  have h3 : 0 ≤ c * c := by
    cases Int.le_total 0 c with
    | inl hc => exact Int.mul_nonneg hc hc
    | inr hc =>
      have hc' : 0 ≤ -c := by rw [← Int.zero_sub c]; exact Int.sub_nonneg.mpr hc
      rw [← Int.neg_mul_neg c c]; exact Int.mul_nonneg hc' hc'
  exact Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem borromean_triple_zero : tripleLinkingProd 0 0 0 = 0 := by rfl

theorem ml_scale_12_factor (m : Int) : 12 * m = 3 * (4 * m) := by
  rw [← Int.mul_assoc 3 4 m]
  rfl

theorem hopf_linking_1 : (1 : Int) * 1 = 1 := by rfl

end AkhmetievLinkInvariant
