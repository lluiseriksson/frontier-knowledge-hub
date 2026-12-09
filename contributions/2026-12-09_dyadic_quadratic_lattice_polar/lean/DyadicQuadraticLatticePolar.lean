namespace DyadicQuadraticLatticePolar

def qForm (c1 c2 a12 x1 x2 : Int) : Int := c1 * (x1 * x1) + c2 * (x2 * x2) + a12 * (x1 * x2)
def polarLam (c1 c2 a12 x1 x2 y1 y2 : Int) : Int :=
  qForm c1 c2 a12 (x1 + y1) (x2 + y2) - qForm c1 c2 a12 x1 x2 - qForm c1 c2 a12 y1 y2
def hypForm (x1 x2 : Int) : Int := x1 * x2
def hypPair (x1 x2 y1 y2 : Int) : Int := x1 * y2 + x2 * y1

private theorem two_mul_eq (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_qform_zero (c1 c2 a12 : Int) : qForm c1 c2 a12 0 0 = 0 := by
  dsimp [qForm]
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem thm02_qform_even_neg (c1 c2 a12 x1 x2 : Int) :
    qForm c1 c2 a12 (-x1) (-x2) = qForm c1 c2 a12 x1 x2 := by
  dsimp [qForm]
  have h1 : (-x1) * (-x1) = x1 * x1 := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have h2 : (-x2) * (-x2) = x2 * x2 := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have h12 : (-x1) * (-x2) = x1 * x2 := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [h1, h2, h12]

theorem thm03_qform_double_four (c1 c2 a12 x1 x2 : Int) :
    qForm c1 c2 a12 (2 * x1) (2 * x2) = 4 * qForm c1 c2 a12 x1 x2 := by
  dsimp [qForm]
  have f4 : ∀ u v : Int, (2 * u) * (2 * v) = 4 * (u * v) := by
    intro u v
    rw [Int.mul_assoc 2 u (2 * v), Int.mul_comm u (2 * v), Int.mul_assoc 2 v u,
        Int.mul_comm v u, ← Int.mul_assoc 2 2 (u * v)]
    rfl
  rw [f4 x1 x1, f4 x2 x2, f4 x1 x2,
      Int.mul_left_comm c1 4, Int.mul_left_comm c2 4, Int.mul_left_comm a12 4,
      ← Int.mul_add 4, ← Int.mul_add 4]

theorem thm04_polar_symm (c1 c2 a12 x1 x2 y1 y2 : Int) :
    polarLam c1 c2 a12 x1 x2 y1 y2 = polarLam c1 c2 a12 y1 y2 x1 x2 := by
  dsimp [polarLam]
  rw [Int.add_comm x1 y1, Int.add_comm x2 y2]
  have s1 : ∀ A B C : Int, A - B - C = A - C - B := by
    intro A B C
    have e1 : A - B = A + -B := Int.sub_eq_add_neg
    have e2 : A + -B - C = A + -B + -C := Int.sub_eq_add_neg
    have e3 : A - C = A + -C := Int.sub_eq_add_neg
    have e4 : A + -C - B = A + -C + -B := Int.sub_eq_add_neg
    rw [e1, e2, e3, e4, Int.add_assoc A (-B) (-C), Int.add_comm (-B) (-C), ← Int.add_assoc]
  exact s1 (qForm c1 c2 a12 (y1 + x1) (y2 + x2)) (qForm c1 c2 a12 x1 x2) (qForm c1 c2 a12 y1 y2)

theorem thm05_polar_diag_doubling (c1 c2 a12 x1 x2 : Int) :
    polarLam c1 c2 a12 x1 x2 x1 x2 = 2 * qForm c1 c2 a12 x1 x2 := by
  dsimp [polarLam]
  rw [← two_mul_eq x1, ← two_mul_eq x2, thm03_qform_double_four c1 c2 a12 x1 x2]
  have h4 : (4 : Int) = 2 + 1 + 1 := by decide
  rw [h4, Int.add_mul (2 + 1) 1 (qForm c1 c2 a12 x1 x2), Int.add_mul 2 1 (qForm c1 c2 a12 x1 x2),
      Int.one_mul]
  have s1 : (2 * qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2) -
      qForm c1 c2 a12 x1 x2 = 2 * qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2 := by
    have e1 : (2 * qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2) -
        qForm c1 c2 a12 x1 x2 =
        (2 * qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2) +
        -(qForm c1 c2 a12 x1 x2) := Int.sub_eq_add_neg
    rw [e1, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [s1]
  have s2 : (2 * qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2) - qForm c1 c2 a12 x1 x2 =
      2 * qForm c1 c2 a12 x1 x2 := by
    have e1 : (2 * qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2) - qForm c1 c2 a12 x1 x2 =
        (2 * qForm c1 c2 a12 x1 x2 + qForm c1 c2 a12 x1 x2) + -(qForm c1 c2 a12 x1 x2) := Int.sub_eq_add_neg
    rw [e1, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  exact s2

theorem thm06_hyp_polar_matches_pair (x1 x2 y1 y2 : Int) :
    hypForm (x1 + y1) (x2 + y2) - hypForm x1 x2 - hypForm y1 y2 = hypPair x1 x2 y1 y2 := by
  dsimp [hypForm, hypPair]
  have cancelR : ∀ p x : Int, (p + x) - x = p := by
    intro p x
    have e1 : (p + x) - x = (p + x) + -x := Int.sub_eq_add_neg
    rw [e1, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  have rearrange : (x1 * x2 + x1 * y2) + (y1 * x2 + y1 * y2) =
      ((x1 * y2 + y1 * x2) + y1 * y2) + x1 * x2 := by
    rw [Int.add_comm (x1 * x2) (x1 * y2),
        swap4 (x1 * y2) (x1 * x2) (y1 * x2) (y1 * y2),
        Int.add_comm (x1 * x2) (y1 * y2),
        ← Int.add_assoc (x1 * y2 + y1 * x2) (y1 * y2) (x1 * x2)]
  rw [Int.add_mul, Int.mul_add x1 x2 y2, Int.mul_add y1 x2 y2, rearrange,
      cancelR ((x1 * y2 + y1 * x2) + y1 * y2) (x1 * x2),
      cancelR (x1 * y2 + y1 * x2) (y1 * y2),
      Int.mul_comm y1 x2]

theorem thm07_hyp_pair_symm (x1 x2 y1 y2 : Int) :
    hypPair x1 x2 y1 y2 = hypPair y1 y2 x1 x2 := by
  dsimp [hypPair]
  rw [Int.mul_comm x1 y2, Int.mul_comm x2 y1, Int.add_comm (y2 * x1) (y1 * x2)]

theorem thm08_hyp_pair_bilinear_left (x1 x2 z1 z2 y1 y2 : Int) :
    hypPair (x1 + z1) (x2 + z2) y1 y2 = hypPair x1 x2 y1 y2 + hypPair z1 z2 y1 y2 := by
  dsimp [hypPair]
  rw [Int.add_mul, Int.add_mul, swap4 (x1 * y2) (z1 * y2) (x2 * y1) (z2 * y1)]

theorem thm09_hyp_pair_diag_two (x1 x2 : Int) :
    hypPair x1 x2 x1 x2 = 2 * hypForm x1 x2 := by
  dsimp [hypPair, hypForm]
  rw [Int.mul_comm x2 x1, ← two_mul_eq (x1 * x2)]

theorem thm10_hyp_pair_scale_left (k x1 x2 y1 y2 : Int) :
    hypPair (k * x1) (k * x2) y1 y2 = k * hypPair x1 x2 y1 y2 := by
  dsimp [hypPair]
  rw [Int.mul_assoc k x1 y2, Int.mul_assoc k x2 y1, ← Int.mul_add]

theorem thm11_polar_zero_left (c1 c2 a12 y1 y2 : Int) :
    polarLam c1 c2 a12 0 0 y1 y2 = 0 := by
  dsimp [polarLam]
  rw [Int.zero_add, Int.zero_add, thm01_qform_zero c1 c2 a12, Int.sub_zero, Int.sub_self]

theorem thm12_polar_zero_right (c1 c2 a12 x1 x2 : Int) :
    polarLam c1 c2 a12 x1 x2 0 0 = 0 := by
  rw [thm04_polar_symm c1 c2 a12 x1 x2 0 0, thm11_polar_zero_left c1 c2 a12 x1 x2]

theorem thm13_hyp_orth_basis : hypPair 1 0 0 1 = 1 ∧ hypPair 1 0 1 0 = 0 := by decide

theorem thm14_hyp_alternating_zero : hypPair 0 0 0 0 = 0 := by decide

theorem thm15_hyp_neg_left (x1 x2 y1 y2 : Int) :
    hypPair (-x1) (-x2) y1 y2 = -hypPair x1 x2 y1 y2 := by
  dsimp [hypPair]
  rw [Int.neg_mul, Int.neg_mul, ← Int.neg_add]

theorem thm16_qform_pos_definite_diag (c1 c2 : Int) (hc1 : 0 < c1) (hc2 : 0 < c2)
    (x1 : Int) (hx1 : x1 ≠ 0) (x2 : Int) :
    0 < qForm c1 c2 0 x1 x2 := by
  dsimp [qForm]
  have hs1 : 0 < x1 * x1 := by
    cases Int.lt_trichotomy x1 0 with
    | inl hn =>
      have hp : 0 < -x1 := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hr =>
      cases hr with
      | inl hz => exact False.elim (hx1 hz)
      | inr hp => exact Int.mul_pos hp hp
  have hx2 : 0 ≤ x2 * x2 := by
    cases Int.le_total 0 x2 with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -x2 := Int.neg_nonneg.mpr h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  have h1 := Int.mul_pos hc1 hs1
  have h2 := Int.mul_nonneg (Int.le_of_lt hc2) hx2
  rw [Int.zero_mul, Int.add_zero]
  have ha := Int.add_le_add_left h2 (c1 * (x1 * x1))
  rw [Int.add_zero] at ha
  exact Int.lt_of_lt_of_le h1 ha

theorem thm17_qform_scale (k c1 c2 a12 x1 x2 : Int) :
    qForm c1 c2 a12 (k * x1) (k * x2) = k * k * qForm c1 c2 a12 x1 x2 := by
  dsimp [qForm]
  have f : ∀ u v : Int, (k * u) * (k * v) = k * k * (u * v) := by
    intro u v
    rw [Int.mul_assoc k u (k * v), ← Int.mul_assoc u k v, Int.mul_comm u k,
        Int.mul_assoc k u v, ← Int.mul_assoc k k (u * v)]
  rw [f x1 x1, f x2 x2, f x1 x2,
      Int.mul_left_comm c1 (k * k), Int.mul_left_comm c2 (k * k), Int.mul_left_comm a12 (k * k),
      ← Int.mul_add (k * k), ← Int.mul_add (k * k)]

theorem thm18_euler_factor_pos (q r : Int) (hq : 1 < q) (hr : 1 ≤ r) :
    1 < r + q := by
  have h1r := Int.add_le_add_right (Int.le_trans (by decide : (0 : Int) ≤ 1) hr) q
  rw [Int.zero_add] at h1r
  exact Int.lt_of_lt_of_le hq h1r

theorem thm19_dyadic_lattice_scale_even (q : Int) :
    2 * q = q + q := two_mul_eq q

theorem thm20_hyp_form_split_zero : hypForm 0 0 = 0 := by decide

end DyadicQuadraticLatticePolar
