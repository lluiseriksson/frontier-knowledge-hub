namespace EntropyInequalitiesSaturations

/-- Absolute difference `|a - b|` on integers. -/
def absDiff (a b : Int) : Int := if a <= b then b - a else a - b

/-- Sharp folded metric modulus `min(d, M - d)` on `[0, M]`. -/
def foldedModulus (d M : Int) : Int := if d <= M - d then d else M - d

theorem absDiff_symm (a b : Int) : absDiff a b = absDiff b a := by
  dsimp [absDiff]
  split <;> split
  · next h1 h2 =>
    have heq : a = b := Int.le_antisymm h1 h2
    subst heq
    rfl
  · rfl
  · rfl
  · next h1 h2 => exact absurd (Int.le_of_lt (Int.not_le.mp h1)) h2

theorem absDiff_nonneg (a b : Int) : 0 <= absDiff a b := by
  dsimp [absDiff]
  split
  · next h => exact Int.sub_nonneg.mpr h
  · next h => exact Int.sub_nonneg.mpr (Int.le_of_lt (Int.not_le.mp h))

theorem absDiff_le_top {a b M : Int} (ha0 : 0 <= a) (haM : a <= M) (hb0 : 0 <= b) (hbM : b <= M) :
    absDiff a b <= M := by
  dsimp [absDiff]
  split
  · next =>
    have hsub : b - a <= M - 0 := Int.sub_le_sub hbM ha0
    rw [Int.sub_zero] at hsub
    exact hsub
  · next =>
    have hsub : a - b <= M - 0 := Int.sub_le_sub haM hb0
    rw [Int.sub_zero] at hsub
    exact hsub

theorem foldedModulus_nonneg {d M : Int} (hd0 : 0 <= d) (hdM : d <= M) : 0 <= foldedModulus d M := by
  dsimp [foldedModulus]
  split
  · exact hd0
  · exact Int.sub_nonneg.mpr hdM

theorem foldedModulus_le_half (d M : Int) : 2 * foldedModulus d M <= M := by
  dsimp [foldedModulus]
  split
  · next h =>
    have hadd := Int.add_le_add_right h d
    have hm : d + d = 2 * d := (Int.two_mul d).symm
    have hs : M - d + d = M := Int.sub_add_cancel M d
    rw [hm, hs] at hadd
    exact hadd
  · next h =>
    have hgt : M - d < d := Int.not_le.mp h
    have hadd := Int.add_le_add_left (Int.le_of_lt hgt) (M - d)
    rw [← Int.two_mul (M - d), Int.sub_add_cancel M d] at hadd
    exact hadd

theorem foldedModulus_symmetry (d M : Int) : foldedModulus (M - d) M = foldedModulus d M := by
  dsimp [foldedModulus]
  have hdbl : M - (M - d) = d := by
    rw [Int.sub_eq_add_neg (a := M) (b := M - d), Int.sub_eq_add_neg (a := M) (b := d)]
    rw [Int.neg_add (a := M) (b := -d), Int.neg_neg]
    rw [← Int.add_assoc M (-M) d, Int.add_right_neg, Int.zero_add]
  rw [hdbl]
  split <;> split
  · next h1 h2 => exact Int.le_antisymm h1 h2
  · rfl
  · rfl
  · next h1 h2 => exact absurd (Int.le_of_lt (Int.not_le.mp h1)) h2

theorem araki_lieb_and_subadditivity {sA sB sAB : Int}
    (hSub : sAB <= sA + sB) (hAL1 : sA - sB <= sAB) (hAL2 : sB - sA <= sAB) :
    absDiff sA sB <= sAB /\ sAB <= sA + sB := by
  refine ⟨?_, hSub⟩
  dsimp [absDiff]
  split
  · exact hAL2
  · exact hAL1

theorem araki_lieb_implies_nonneg {sA sB sAB : Int} (hAL1 : sA - sB <= sAB) (hAL2 : sB - sA <= sAB) :
    0 <= sAB := by
  have h0 : 0 <= absDiff sA sB := absDiff_nonneg sA sB
  have hle : absDiff sA sB <= sAB := by
    dsimp [absDiff]
    split
    · exact hAL2
    · exact hAL1
  exact Int.le_trans h0 hle

theorem product_state_saturates_both {sA sB : Int} (hA : 0 <= sA) (hB : 0 <= sB) :
    sA + sB <= sA + sB /\ absDiff sA sB <= sA + sB := by
  refine ⟨Int.le_refl _, ?_⟩
  dsimp [absDiff]
  split
  · have h1 := Int.sub_le_sub (Int.le_refl sB) hA
    rw [Int.sub_zero] at h1
    have h2 := Int.add_le_add_right hA sB
    rw [Int.zero_add] at h2
    exact Int.le_trans h1 h2
  · have h1 := Int.sub_le_sub (Int.le_refl sA) hB
    rw [Int.sub_zero] at h1
    have h2 := Int.add_le_add_left hB sA
    rw [Int.add_zero] at h2
    exact Int.le_trans h1 h2

theorem pure_marginal_equality {sB sAB : Int} (h1 : sB <= sAB) (h2 : sAB <= sB) : sAB = sB :=
  Int.le_antisymm h2 h1

theorem power_prefactor_base_lt_one {v : Int} (hv : 1 < v) : v - 1 < v := by
  have _ := hv
  have h := Int.add_lt_add_left (by decide : (-1 : Int) < 0) v
  rw [← Int.sub_eq_add_neg, Int.add_zero] at h
  exact h

theorem power_prefactor_base_pos {v : Int} (hv : 1 < v) : 0 < v - 1 :=
  Int.sub_pos.mpr hv

theorem holder_exponent_denom_pos {den num : Int} (h : num < den) : 0 < den - num :=
  Int.sub_pos.mpr h

theorem l1_norm_nonneg (x y : Int) : 0 <= absDiff x 0 + absDiff y 0 :=
  Int.add_nonneg (absDiff_nonneg x 0) (absDiff_nonneg y 0)

theorem triangle_absDiff (a b c : Int) : absDiff a c <= absDiff a b + absDiff b c := by
  have sub_le : forall x y : Int, x - y <= absDiff x y := by
    intro x y
    dsimp [absDiff]
    split
    · next h =>
      have h0 : x - y <= 0 := by
        have ha := Int.add_le_add_right h (-y)
        rw [Int.add_right_neg, ← Int.sub_eq_add_neg (a := x) (b := y)] at ha
        exact ha
      have h0b : 0 <= y - x := Int.sub_nonneg.mpr h
      exact Int.le_trans h0 h0b
    · exact Int.le_refl _
  have rsub_le : forall x y : Int, y - x <= absDiff x y := by
    intro x y
    rw [absDiff_symm]
    exact sub_le y x
  dsimp [absDiff]
  split
  · have hsplit : c - a = (b - a) + (c - b) := by
      rw [Int.sub_eq_add_neg (a := b) (b := a), Int.sub_eq_add_neg (a := c) (b := b)]
      rw [Int.add_comm (b + -a) (c + -b), Int.add_assoc c (-b) (b + -a)]
      rw [← Int.add_assoc (-b) b (-a), Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := c) (b := a)]
    rw [hsplit]
    exact Int.add_le_add (rsub_le a b) (rsub_le b c)
  · have hsplit : a - c = (a - b) + (b - c) := by
      rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := c)]
      rw [Int.add_assoc a (-b) (b + -c), ← Int.add_assoc (-b) b (-c), Int.add_left_neg, Int.zero_add]
      rw [← Int.sub_eq_add_neg (a := a) (b := c)]
    rw [hsplit]
    exact Int.add_le_add (sub_le a b) (sub_le b c)

theorem klein_nonneg_margin {k : Int} (hk : 0 <= k) : 0 <= 2 * k :=
  Int.mul_nonneg (by decide) hk

theorem pinsker_quadratic_margin {kl l1Sq : Int} (h : l1Sq <= 2 * kl) (hl : 0 <= l1Sq) : 0 <= kl := by
  have h2 : 0 <= 2 * kl := Int.le_trans hl h
  if hk : 0 <= kl then
    exact hk
  else
    have hneg : kl < 0 := Int.not_le.mp hk
    have h2neg : 2 * kl < 0 := Int.mul_neg_of_pos_of_neg (by decide) hneg
    exact absurd h2 (Int.not_le.mpr h2neg)

theorem modulus_endpoint_attained (c M : Int) : foldedModulus c M <= c := by
  dsimp [foldedModulus]
  split
  · exact Int.le_refl c
  · next h => exact Int.le_of_lt (Int.not_le.mp h)

theorem uniform_l1_dim_scale {d M : Int} (hd : 0 < d) (hM : 0 <= M) : 0 <= d * M :=
  Int.mul_nonneg (Int.le_of_lt hd) hM

theorem bipartite_triangle_sum {sA sB sAB : Int} (h : sA - sB <= sAB) : sA <= sB + sAB := by
  have h1 := Int.add_le_add_right h sB
  rw [Int.sub_add_cancel, Int.add_comm sAB sB] at h1
  exact h1

end EntropyInequalitiesSaturations
