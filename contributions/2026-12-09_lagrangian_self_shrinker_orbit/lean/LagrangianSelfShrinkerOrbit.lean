namespace LagrangianSelfShrinkerOrbit

def weightC (m n : Int) : Int := 2 * (m + n)
def nBVal (m n x : Int) : Int := weightC m n - m * x
def nRVal (m n x : Int) : Int := n * x + nBVal m n x
def nDVal (m n x : Int) : Int := n * (m * m * x) + n * n * nBVal m n x
def ellipseResid (m n x nb : Int) : Int := m * x + nb - weightC m n

private theorem two_mul_eq (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_ellipse_identity_exact (m n x : Int) :
    m * x + nBVal m n x = weightC m n := by
  dsimp [nBVal]
  have s1 : weightC m n - m * x = weightC m n + -(m * x) := Int.sub_eq_add_neg
  rw [s1, Int.add_comm (m * x) (weightC m n + -(m * x)), Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem thm02_clifford_midpoint_b (m n : Int) :
    nBVal m n 2 = 2 * n := by
  dsimp [nBVal, weightC]
  rw [Int.mul_add 2 m n, Int.mul_comm m 2]
  have s1 : (2 * m + 2 * n) - 2 * m = (2 * m + 2 * n) + -(2 * m) := Int.sub_eq_add_neg
  rw [s1, Int.add_comm (2 * m) (2 * n), Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem thm03_clifford_midpoint_r (m n : Int) :
    nRVal m n 2 = 4 * n := by
  dsimp [nRVal]
  rw [thm02_clifford_midpoint_b m n, Int.mul_comm n 2]
  have h22 : 2 * n + 2 * n = 4 * n := by
    have h4 : (4 : Int) = 2 + 2 := by decide
    rw [h4, Int.add_mul]
  exact h22

theorem thm04_clifford_midpoint_d (m n : Int) :
    nDVal m n 2 = 2 * n * (m * m + n * n) := by
  dsimp [nDVal]
  rw [thm02_clifford_midpoint_b m n]
  have h1 : n * (m * m * 2) = 2 * n * (m * m) := by
    rw [Int.mul_comm (m * m) 2, ← Int.mul_assoc n 2 (m * m), Int.mul_comm n 2]
  have h2 : n * n * (2 * n) = 2 * n * (n * n) := by
    rw [Int.mul_comm (n * n) (2 * n)]
  rw [h1, h2, ← Int.mul_add (2 * n)]

theorem thm05_nr_linear_form (m n x : Int) :
    nRVal m n x = weightC m n + (n - m) * x := by
  dsimp [nRVal, nBVal]
  have s1 : weightC m n - m * x = weightC m n + -(m * x) := Int.sub_eq_add_neg
  have s2 : n * x - m * x = n * x + -(m * x) := Int.sub_eq_add_neg
  rw [s1, Int.sub_mul, s2, Int.add_comm (n * x) (weightC m n + -(m * x)),
      Int.add_assoc (weightC m n) (-(m * x)) (n * x), Int.add_comm (-(m * x)) (n * x)]

theorem thm06_nb_pos_on_arc (m n : Int) (hm : 0 < m) (x : Int) (hx : m * x < weightC m n) :
    0 < nBVal m n x := by
  have _ := hm
  dsimp [nBVal]
  exact Int.sub_pos.mpr hx

theorem thm07_nr_pos_on_arc (m n x : Int) (hn : 0 < n) (hx : 0 < x) (hb : 0 < nBVal m n x) :
    0 < nRVal m n x := by
  dsimp [nRVal]
  exact Int.add_pos (Int.mul_pos hn hx) hb

theorem thm08_nd_pos_on_arc (m n x : Int) (hm : m ≠ 0) (hn : 0 < n) (hx : 0 < x) (hb : 0 < nBVal m n x) :
    0 < nDVal m n x := by
  dsimp [nDVal]
  have hm2 : 0 < m * m := by
    cases Int.lt_trichotomy m 0 with
    | inl hlt =>
      have hp : 0 < -m := Int.neg_pos.mpr hlt
      have hmm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hmm
      exact hmm
    | inr hr =>
      cases hr with
      | inl hz => exact False.elim (hm hz)
      | inr hp => exact Int.mul_pos hp hp
  exact Int.add_pos (Int.mul_pos hn (Int.mul_pos hm2 hx)) (Int.mul_pos (Int.mul_pos hn hn) hb)

theorem thm09_nr_monotone_when_n_gt_m (m n x1 x2 : Int) (hmn : m ≤ n) (hx : x1 ≤ x2) :
    nRVal m n x1 ≤ nRVal m n x2 := by
  rw [thm05_nr_linear_form m n x1, thm05_nr_linear_form m n x2]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hx (Int.sub_nonneg.mpr hmn)) (weightC m n)

theorem thm10_nr_antitone_when_m_gt_n (m n x1 x2 : Int) (hmn : n ≤ m) (hx : x1 ≤ x2) :
    nRVal m n x2 ≤ nRVal m n x1 := by
  rw [thm05_nr_linear_form m n x1, thm05_nr_linear_form m n x2]
  have hneg : (n - m) * x2 ≤ (n - m) * x1 := by
    have hdx := Int.sub_nonneg.mpr hx
    have hmn0 : 0 ≤ m - n := Int.sub_nonneg.mpr hmn
    have hp := Int.mul_nonneg hmn0 hdx
    have hs := Int.neg_le_neg hp
    rw [Int.neg_zero] at hs
    have hflip : -(m - n) = n - m := by
      have s1 : m - n = m + -n := Int.sub_eq_add_neg
      have s2 : n - m = n + -m := Int.sub_eq_add_neg
      rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-m) n]
    rw [← Int.neg_mul, hflip, Int.mul_sub] at hs
    have s1 : (n - m) * x2 - (n - m) * x1 = (n - m) * x2 + -((n - m) * x1) := Int.sub_eq_add_neg
    have ha := Int.add_le_add_right hs ((n - m) * x1)
    rw [Int.zero_add, s1, Int.add_assoc, Int.add_left_neg, Int.add_zero] at ha
    exact ha
  exact Int.add_le_add_left hneg (weightC m n)

theorem thm11_weight_c_symm (m n : Int) : weightC m n = weightC n m := by
  dsimp [weightC]; rw [Int.add_comm m n]

theorem thm12_weight_c_pos (hm : 0 < m) (hn : 0 < n) : 0 < weightC m n := by
  dsimp [weightC]; exact Int.mul_pos (by decide : (0 : Int) < 2) (Int.add_pos hm hn)

theorem thm13_clifford_in_range (hm : 0 < m) (hn : 0 < n) : 2 * m < weightC m n := by
  dsimp [weightC]
  rw [Int.mul_add 2 m n]
  have ha := Int.add_lt_add_left (Int.mul_pos (by decide : (0 : Int) < 2) hn) (2 * m)
  rw [Int.add_zero] at ha
  have _ := hm
  exact ha

theorem thm14_nb_antitone_x (m n x1 x2 : Int) (hm : 0 ≤ m) (hx : x1 ≤ x2) :
    nBVal m n x2 ≤ nBVal m n x1 := by
  dsimp [nBVal]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hx hm) (weightC m n)

theorem thm15_nr_symmetric_swap (m x : Int) :
    nRVal m m x = weightC m m := by
  rw [thm05_nr_linear_form m m x, Int.sub_self, Int.zero_mul, Int.add_zero]

theorem thm16_clifford_d_symm (m n : Int) : m * nDVal m n 2 = n * nDVal n m 2 := by
  rw [thm04_clifford_midpoint_d m n, thm04_clifford_midpoint_d n m,
      Int.add_comm (n * n) (m * m),
      ← Int.mul_assoc m (2 * n) (m * m + n * n),
      ← Int.mul_assoc n (2 * m) (m * m + n * n),
      ← Int.mul_assoc m 2 n, Int.mul_comm m 2, Int.mul_assoc 2 m n,
      ← Int.mul_assoc n 2 m, Int.mul_comm n 2, Int.mul_assoc 2 n m, Int.mul_comm n m]

theorem thm17_nr_step_diff (m n x1 x2 : Int) :
    nRVal m n x2 - nRVal m n x1 = (n - m) * (x2 - x1) := by
  rw [thm05_nr_linear_form m n x1, thm05_nr_linear_form m n x2, Int.mul_sub]
  have s1 : (weightC m n + (n - m) * x2) - (weightC m n + (n - m) * x1) =
      (weightC m n + (n - m) * x2) + -(weightC m n + (n - m) * x1) := Int.sub_eq_add_neg
  have s2 : (n - m) * x2 - (n - m) * x1 = (n - m) * x2 + -((n - m) * x1) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add,
      swap4 (weightC m n) ((n - m) * x2) (-weightC m n) (-((n - m) * x1)),
      Int.add_right_neg, Int.zero_add]

theorem thm18_ellipse_resid_zero (m n x : Int) :
    ellipseResid m n x (nBVal m n x) = 0 := by
  dsimp [ellipseResid]
  rw [thm01_ellipse_identity_exact m n x, Int.sub_self]

theorem thm19_diagonal_m_eq_n_l_bound (m : Int) (hm : 0 < m) :
    weightC m m = 4 * m := by
  have _ := hm
  dsimp [weightC]
  rw [← two_mul_eq m, ← Int.mul_assoc 2 2 m]
  rfl

theorem thm20_nb_at_zero (m n : Int) : nBVal m n 0 = weightC m n := by
  dsimp [nBVal]; rw [Int.mul_zero, Int.sub_zero]

end LagrangianSelfShrinkerOrbit
