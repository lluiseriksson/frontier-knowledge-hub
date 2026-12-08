namespace PositivityMattersQuarticsSextics

def quarticCurve (x2 y2 : Int) : Int := x2 * x2 + x2 * y2 + y2 * y2

def circQuartic (x2 y2 : Int) : Int := (x2 + y2) * (x2 + y2)

def fermatQuartic (x2 y2 : Int) : Int := x2 * x2 + y2 * y2

def sexticCurve (x2 y2 : Int) : Int :=
  x2 * x2 * x2 + 2 * x2 * x2 * y2 + 2 * x2 * y2 * y2 + y2 * y2 * y2

def expandEnergy (iNu dotU iTau : Int) : Int := iNu + 2 * dotU + iTau

theorem circ_quartic_expand (x2 y2 : Int) :
    circQuartic x2 y2 = fermatQuartic x2 y2 + 2 * (x2 * y2) := by
  unfold circQuartic fermatQuartic
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y2 x2]
  rw [Int.add_assoc (x2 * x2) (x2 * y2) (x2 * y2 + y2 * y2)]
  rw [← Int.add_assoc (x2 * y2) (x2 * y2) (y2 * y2), ← Int.two_mul (x2 * y2)]
  rw [Int.add_comm (2 * (x2 * y2)) (y2 * y2)]
  rw [← Int.add_assoc (x2 * x2) (y2 * y2) (2 * (x2 * y2))]

theorem fermat_le_quartic (x2 y2 : Int) (hx : 0 ≤ x2) (hy : 0 ≤ y2) :
    fermatQuartic x2 y2 ≤ quarticCurve x2 y2 := by
  unfold fermatQuartic quarticCurve
  rw [Int.add_assoc (x2 * x2) (x2 * y2) (y2 * y2)]
  exact Int.add_le_add_left (Int.le_add_of_nonneg_left (Int.mul_nonneg hx hy)) (x2 * x2)

theorem quartic_le_circ (x2 y2 : Int) (hx : 0 ≤ x2) (hy : 0 ≤ y2) :
    quarticCurve x2 y2 ≤ circQuartic x2 y2 := by
  rw [circ_quartic_expand x2 y2]
  unfold quarticCurve fermatQuartic
  rw [Int.add_assoc (x2 * x2) (x2 * y2) (y2 * y2), Int.add_comm (x2 * y2) (y2 * y2)]
  rw [← Int.add_assoc (x2 * x2) (y2 * y2) (x2 * y2), Int.two_mul (x2 * y2)]
  rw [← Int.add_assoc (x2 * x2 + y2 * y2) (x2 * y2) (x2 * y2)]
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hx hy)

theorem fermat_le_circ (x2 y2 : Int) (hx : 0 ≤ x2) (hy : 0 ≤ y2) :
    fermatQuartic x2 y2 ≤ circQuartic x2 y2 :=
  Int.le_trans (fermat_le_quartic x2 y2 hx hy) (quartic_le_circ x2 y2 hx hy)

theorem expand_at_zero_tau (iNu dotU : Int) :
    expandEnergy iNu dotU 0 = iNu + 2 * dotU := by
  unfold expandEnergy
  exact Int.add_zero (iNu + 2 * dotU)

theorem expand_orthogonal_cnd (iNu iTau : Int) (hcnd : iTau ≤ 0) :
    expandEnergy iNu 0 iTau ≤ iNu := by
  unfold expandEnergy
  rw [Int.mul_zero, Int.add_zero]
  have hle := Int.add_le_add_left hcnd iNu
  rw [Int.add_zero] at hle
  exact hle

theorem concavity_diff_nonpos (iBar iTau : Int) (h : iTau ≤ 0) :
    iBar + iTau ≤ iBar := by
  have hle := Int.add_le_add_left h iBar
  rw [Int.add_zero] at hle
  exact hle

theorem signed_dominates_prob (mPlus gap : Int) (hgap : 0 ≤ gap) :
    mPlus ≤ mPlus + gap := Int.le_add_of_nonneg_right hgap

theorem rendezvous_enclosure (uMin r uMax : Int) (h1 : uMin ≤ r) (h2 : r ≤ uMax) :
    uMin ≤ uMax := Int.le_trans h1 h2

theorem rect_3_4_5_pyth : (3 : Nat) ^ 2 + 4 ^ 2 = 5 ^ 2 := by decide

theorem rect_uniform_potential_sum : (0 : Nat) + 3 + 4 + 5 = 12 := by rfl

theorem rect_uniform_mean_3 : (12 : Nat) / 4 = 3 := by rfl

theorem cnd_vec1_neg : (2 : Int) * (-3) < 0 := by decide

theorem cnd_vec2_neg : (6 : Int) - 10 < 0 := by decide

theorem sextic_circ_at_unit : circQuartic 1 1 * (1 + 1) = 8 := by rfl

theorem sextic_fermat_at_unit : sexticCurve 1 1 = 6 := by rfl

theorem sextic_lt_circ_at_unit : sexticCurve 1 1 < 8 := by decide

theorem signed_density_sum_pos (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a + b := Int.add_nonneg ha hb

theorem lipschitz_dist_symm (x y : Int) : x - y = -(y - x) := by
  rw [@Int.sub_eq_add_neg x y, @Int.sub_eq_add_neg y x, @Int.neg_add y (-x), Int.neg_neg x]
  exact Int.add_comm x (-y)

theorem max_u_nonneg_of_dist (u : Int) (hu : 0 ≤ u) : 0 ≤ u + u := Int.add_nonneg hu hu

end PositivityMattersQuarticsSextics
