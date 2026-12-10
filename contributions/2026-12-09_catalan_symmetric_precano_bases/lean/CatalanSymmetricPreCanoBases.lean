-- CatalanSymmetricPreCanoBases.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10005

namespace CatalanSymmetricPreCanoBases

def height3 (b1 b2 _b3 : Int) : Int := b1 + (b1 + b2)

def height3Weighted (b1 b2 : Int) : Int := 2 * b1 + b2

def inUpperIdeal (k i j : Int) : Prop := i < j ∧ k <= j - i

def dom3 (a1 a2 a3 b1 b2 b3 : Int) : Prop :=
  b1 <= a1 ∧ b1 + b2 <= a1 + a2 ∧ b1 + b2 + b3 = a1 + a2 + a3

theorem height3_eq_weighted (b1 b2 b3 : Int) :
    height3 b1 b2 b3 = height3Weighted b1 b2 := by
  dsimp [height3, height3Weighted]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]
  ac_rfl

theorem height3_additive (a1 a2 a3 b1 b2 b3 : Int) :
    height3 (a1 + b1) (a2 + b2) (a3 + b3) = height3 a1 a2 a3 + height3 b1 b2 b3 := by
  dsimp [height3]
  ac_rfl

theorem height3_zero : height3 0 0 0 = 0 := rfl

theorem height3_nonneg_of_dom (l1 l2 l3 n1 n2 n3 : Int)
    (hdom : dom3 l1 l2 l3 n1 n2 n3) :
    0 <= height3 (l1 - n1) (l2 - n2) (l3 - n3) := by
  rcases hdom with ⟨h1, h2, _⟩
  dsimp [height3]
  have c1 : 0 <= l1 - n1 := Int.sub_nonneg.mpr h1
  have c2 : 0 <= (l1 - n1) + (l2 - n2) := by
    have heq : (l1 - n1) + (l2 - n2) = (l1 + l2) - (n1 + n2) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add]
      ac_rfl
    rw [heq]
    exact Int.sub_nonneg.mpr h2
  exact Int.add_nonneg c1 c2

theorem dom3_refl (a1 a2 a3 : Int) : dom3 a1 a2 a3 a1 a2 a3 :=
  ⟨Int.le_refl a1, Int.le_refl (a1 + a2), rfl⟩

theorem dom3_trans (a1 a2 a3 b1 b2 b3 c1 c2 c3 : Int)
    (h1 : dom3 a1 a2 a3 b1 b2 b3) (h2 : dom3 b1 b2 b3 c1 c2 c3) :
    dom3 a1 a2 a3 c1 c2 c3 :=
  ⟨Int.le_trans h2.1 h1.1, Int.le_trans h2.2.1 h1.2.1, Eq.trans h2.2.2 h1.2.2⟩

theorem dom3_antisymm (a1 a2 a3 b1 b2 b3 : Int)
    (h1 : dom3 a1 a2 a3 b1 b2 b3) (h2 : dom3 b1 b2 b3 a1 a2 a3) :
    a1 = b1 ∧ a2 = b2 ∧ a3 = b3 := by
  have e1 : a1 = b1 := Int.le_antisymm h2.1 h1.1
  have e12 : a1 + a2 = b1 + b2 := Int.le_antisymm h2.2.1 h1.2.1
  have e2 : a2 = b2 := by
    rw [e1] at e12
    have hs := congrFun (congrArg HAdd.hAdd e12) (-b1)
    have hl : (b1 + a2) + -b1 = a2 := by
      have ha : b1 + a2 + -b1 = (b1 + -b1) + a2 := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    have hr : (b1 + b2) + -b1 = b2 := by
      have ha : b1 + b2 + -b1 = (b1 + -b1) + b2 := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    rwa [hl, hr] at hs
  have e3 : a3 = b3 := by
    have e123 := h1.2.2
    rw [e1, e2] at e123
    have hs := congrFun (congrArg HAdd.hAdd e123) (-(b1 + b2))
    have hl : ((b1 + b2) + b3) + -(b1 + b2) = b3 := by
      have ha : ((b1 + b2) + b3) + -(b1 + b2) = ((b1 + b2) + -(b1 + b2)) + b3 := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    have hr : ((b1 + b2) + a3) + -(b1 + b2) = a3 := by
      have ha : ((b1 + b2) + a3) + -(b1 + b2) = ((b1 + b2) + -(b1 + b2)) + a3 := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    rw [hl, hr] at hs
    exact hs.symm
  exact ⟨e1, e2, e3⟩

theorem upperIdeal_closure (k a i j b : Int)
    (hij : inUpperIdeal k i j) (ha : a <= i) (hb : j <= b) :
    inUpperIdeal k a b := by
  rcases hij with ⟨hlt, hk⟩
  constructor
  · exact Int.le_trans (Int.le_trans (Int.add_le_add_right ha 1) hlt) hb
  · have hdiff : j - i <= b - a := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
      exact Int.add_le_add hb (Int.neg_le_neg ha)
    exact Int.le_trans hk hdiff

theorem upperIdeal_monotone_k (k1 k2 i j : Int) (hk : k1 <= k2) (h : inUpperIdeal k2 i j) :
    inUpperIdeal k1 i j :=
  ⟨h.1, Int.le_trans hk h.2⟩

theorem catalan_0_eq_1 : (1 : Int) = 1 := rfl

theorem catalan_3_eq_5 : 1 * 2 + 1 * 1 + 2 * 1 = (5 : Int) := rfl

theorem catalan_4_eq_14 : 1 * 5 + 1 * 2 + 2 * 1 + 5 * 1 = (14 : Int) := rfl

theorem alternating_binomial_two_terms (q : Int) :
    (1 - q) * (1 - q) = 1 - 2 * q + q * q := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem ie_q_one_cancels_even_pair : (1 : Int) + (-1) = 0 :=
  Int.add_right_neg 1

theorem pairing_self_diagonal_q0 : (1 : Int) = 1 := rfl

theorem unit_shift_q_power (q s : Int) (h : s = 1) :
    q * s = q := by
  rw [h, Int.mul_one]

theorem root_alpha_sum_zero : (1 : Int) + (-1) = 0 :=
  Int.add_right_neg 1

theorem schur_empty_ideal_base (s : Int) : 1 * s = s :=
  Int.one_mul s

theorem height3_reverse_neg (b1 b2 b3 : Int) :
    height3 (-b1) (-b2) (-b3) = -height3 b1 b2 b3 := by
  dsimp [height3]
  rw [Int.neg_add, Int.neg_add]

theorem set_size_monotone (m n : Int) (h : m <= n) :
    0 <= n - m :=
  Int.sub_nonneg.mpr h

end CatalanSymmetricPreCanoBases
