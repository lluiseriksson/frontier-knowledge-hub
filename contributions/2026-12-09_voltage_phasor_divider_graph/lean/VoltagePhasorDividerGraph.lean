namespace VoltagePhasorDividerGraph

def dirichletEdge (w vf vt : Int) : Int := w * ((vf - vt) * (vf - vt))
def incidenceColSum : Int := 1 + (-1)
def dividerSplitNum (zL vM : Int) : Int := zL * vM
def dividerDen (zL zM : Int) : Int := zL + zM
def dividerBalance (zL zM vM : Int) : Int := zL * vM + zM * vM
def laplacianTwoNode (w v1 v2 : Int) : Int :=
  v1 * (w * (v1 - v2)) + v2 * (w * (v2 - v1))

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_incidence_col_sum_zero : incidenceColSum = 0 := by decide

theorem thm02_dirichlet_edge_nonneg (w vf vt : Int) (hw : 0 ≤ w) :
    0 ≤ dirichletEdge w vf vt := by
  dsimp [dirichletEdge]
  exact Int.mul_nonneg hw (sq_nonneg (vf - vt))

theorem thm03_dirichlet_zero_on_uniform (w c : Int) :
    dirichletEdge w c c = 0 := by
  dsimp [dirichletEdge]
  rw [Int.sub_self]
  exact Int.mul_zero w

theorem thm04_dirichlet_symm (w vf vt : Int) :
    dirichletEdge w vf vt = dirichletEdge w vt vf := by
  dsimp [dirichletEdge]
  have hflip : vf - vt = -(vt - vf) := by
    have s1 : vf - vt = vf + -vt := Int.sub_eq_add_neg
    have s2 : vt - vf = vt + -vf := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm vf (-vt)]
  have hsq : (-(vt - vf)) * (-(vt - vf)) = (vt - vf) * (vt - vf) := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hflip, hsq]

theorem thm05_dirichlet_strict_pos (w vf vt : Int) (hw : 0 < w) (hne : vf ≠ vt) :
    0 < dirichletEdge w vf vt := by
  dsimp [dirichletEdge]
  have hd : 0 < (vf - vt) * (vf - vt) := by
    cases Int.lt_trichotomy vf vt with
    | inl hlt =>
      have hn : 0 < vt - vf := Int.sub_pos.mpr hlt
      have hflip : vt - vf = -(vf - vt) := by
        have s1 : vt - vf = vt + -vf := Int.sub_eq_add_neg
        have s2 : vf - vt = vf + -vt := Int.sub_eq_add_neg
        rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm vt (-vf)]
      rw [hflip] at hn
      have hm := Int.mul_pos hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hr =>
      cases hr with
      | inl heq => exact False.elim (hne heq)
      | inr hgt =>
        have hp := Int.sub_pos.mpr hgt
        exact Int.mul_pos hp hp
  exact Int.mul_pos hw hd

theorem thm06_laplacian_two_node_equals_dirichlet (w v1 v2 : Int) :
    laplacianTwoNode w v1 v2 = dirichletEdge w v1 v2 := by
  dsimp [laplacianTwoNode, dirichletEdge]
  have hflip : v2 - v1 = -(v1 - v2) := by
    have s1 : v2 - v1 = v2 + -v1 := Int.sub_eq_add_neg
    have s2 : v1 - v2 = v1 + -v2 := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm v2 (-v1)]
  rw [hflip, Int.mul_neg w (v1 - v2), Int.mul_neg v2 (w * (v1 - v2)),
      Int.mul_comm v1 (w * (v1 - v2)), Int.mul_comm v2 (w * (v1 - v2)),
      ← Int.sub_eq_add_neg, ← Int.mul_sub (w * (v1 - v2)) v1 v2,
      Int.mul_assoc w (v1 - v2) (v1 - v2)]

theorem thm07_laplacian_two_node_nonneg (w v1 v2 : Int) (hw : 0 ≤ w) :
    0 ≤ laplacianTwoNode w v1 v2 := by
  rw [thm06_laplacian_two_node_equals_dirichlet w v1 v2]
  exact thm02_dirichlet_edge_nonneg w v1 v2 hw

theorem thm08_laplacian_shift_invariance (w v1 v2 c : Int) :
    dirichletEdge w (v1 + c) (v2 + c) = dirichletEdge w v1 v2 := by
  dsimp [dirichletEdge]
  have hs : (v1 + c) - (v2 + c) = v1 - v2 := by
    have s1 : (v1 + c) - (v2 + c) = (v1 + c) + -(v2 + c) := Int.sub_eq_add_neg
    have s2 : v1 - v2 = v1 + -v2 := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add,
        Int.add_assoc v1 c (-v2 + -c),
        Int.add_comm (-v2) (-c), ← Int.add_assoc c (-c) (-v2),
        Int.add_right_neg, Int.zero_add]
  rw [hs]

theorem thm09_divider_conservation (zL zM vM : Int) :
    dividerBalance zL zM vM = dividerDen zL zM * vM := by
  dsimp [dividerBalance, dividerDen]
  rw [← Int.add_mul]

theorem thm10_divider_le_input (zL zM vM : Int) (hl : 0 ≤ zL) (hm : 0 ≤ zM) (hv : 0 ≤ vM) :
    dividerSplitNum zL vM ≤ dividerDen zL zM * vM := by
  have _ := hl
  dsimp [dividerSplitNum, dividerDen]
  have hz : zL ≤ zL + zM := by
    have ha := Int.add_le_add_left hm zL
    rw [Int.add_zero] at ha
    exact ha
  exact Int.mul_le_mul_of_nonneg_right hz hv

theorem thm11_divider_symm_open_circuit (_zM vM : Int) :
    dividerSplitNum 0 vM = 0 := by
  dsimp [dividerSplitNum]
  exact Int.zero_mul vM

theorem thm12_divider_short_circuit_unity (zL vM : Int) :
    dividerDen zL 0 * vM = dividerSplitNum zL vM := by
  dsimp [dividerDen, dividerSplitNum]
  rw [Int.add_zero]

theorem thm13_divider_equal_branches (z vM : Int) :
    2 * dividerSplitNum z vM = dividerDen z z * vM := by
  dsimp [dividerSplitNum, dividerDen]
  have h2 : (2 : Int) = 1 + 1 := by decide
  rw [← Int.mul_assoc 2 z vM, h2, Int.add_mul, Int.one_mul]

theorem thm14_dirichlet_monotone_in_weight (w1 w2 vf vt : Int) (hw : w1 ≤ w2) :
    dirichletEdge w1 vf vt ≤ dirichletEdge w2 vf vt := by
  dsimp [dirichletEdge]
  exact Int.mul_le_mul_of_nonneg_right hw (sq_nonneg (vf - vt))

theorem thm15_dirichlet_quadratic_scale (w k vf vt : Int) :
    dirichletEdge w (k * vf) (k * vt) = k * k * dirichletEdge w vf vt := by
  dsimp [dirichletEdge]
  rw [← Int.mul_sub k vf vt]
  have f : ∀ a b : Int, (a * b) * (a * b) = (a * a) * (b * b) := by
    intro a b
    rw [Int.mul_assoc a b (a * b), ← Int.mul_assoc b a b, Int.mul_comm b a,
        Int.mul_assoc a b b, ← Int.mul_assoc a a (b * b)]
  rw [f k (vf - vt), Int.mul_left_comm w (k * k)]

theorem thm16_divider_den_pos (zL zM : Int) (hL : 0 < zL) (hM : 0 ≤ zM) :
    0 < dividerDen zL zM := by
  dsimp [dividerDen]
  have ha := Int.add_le_add_left hM zL
  rw [Int.add_zero] at ha
  exact Int.lt_of_lt_of_le hL ha

theorem thm17_attenuation_unity_dc : (1 : Int) * 1 - 0 * 0 = 1 := by decide

theorem thm18_zero_edge_susceptance (vf vt : Int) :
    dirichletEdge 0 vf vt = 0 := by
  dsimp [dirichletEdge]
  exact Int.zero_mul ((vf - vt) * (vf - vt))

theorem thm19_divider_monotone_vM (zL v1 v2 : Int) (hz : 0 ≤ zL) (hv : v1 ≤ v2) :
    dividerSplitNum zL v1 ≤ dividerSplitNum zL v2 := by
  dsimp [dividerSplitNum]
  exact Int.mul_le_mul_of_nonneg_left hv hz

theorem thm20_two_node_zero_on_equal (w c : Int) :
    laplacianTwoNode w c c = 0 := by
  rw [thm06_laplacian_two_node_equals_dirichlet w c c, thm03_dirichlet_zero_on_uniform w c]

end VoltagePhasorDividerGraph
