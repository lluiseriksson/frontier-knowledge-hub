/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11501
  Lezcano & Jeon — N=2 Boundary Supersymmetry Chiral Projector Algebra
  (20 theorems, Init-only).
-/

namespace SusyBoundaryChiralProjector

def pPlus2 (g : Int) : Int := 1 + g

def pMinus2 (g : Int) : Int := 1 - g

def chiralVec (g eps : Int) : Int := (1 + g) * eps

theorem proj_sum_eq_two (g : Int) : pPlus2 g + pMinus2 g = 2 := by
  unfold pPlus2 pMinus2
  rw [@Int.sub_eq_add_neg 1 g, <- Int.add_assoc (1 + g) 1 (-g), Int.add_assoc 1 g 1]
  rw [Int.add_comm g 1, <- Int.add_assoc 1 1 g, Int.add_assoc (1 + 1) g (-g)]
  rw [Int.add_right_neg, Int.add_zero]
  rfl

theorem proj_diff_eq_two_g (g : Int) : pPlus2 g - pMinus2 g = 2 * g := by
  unfold pPlus2 pMinus2
  rw [@Int.sub_eq_add_neg 1 g, @Int.sub_eq_add_neg (1 + g) (1 + -g)]
  rw [@Int.neg_add 1 (-g), Int.neg_neg]
  rw [Int.add_assoc 1 g (-1 + g), Int.add_comm g (-1 + g), Int.add_assoc (-1) g g]
  rw [<- Int.add_assoc 1 (-1) (g + g), Int.add_right_neg, Int.zero_add]
  exact (Int.two_mul g).symm

theorem proj_plus_minus_prod (g : Int) : pPlus2 g * pMinus2 g = 1 - g * g := by
  unfold pPlus2 pMinus2
  rw [@Int.sub_eq_add_neg 1 g, Int.add_mul 1 g (1 + -g), @Int.mul_add 1 1 (-g), @Int.mul_add g 1 (-g)]
  rw [Int.one_mul, Int.one_mul, Int.mul_one, Int.mul_neg g g]
  rw [Int.add_assoc 1 (-g) (g + -(g * g)), <- Int.add_assoc (-g) g (-(g * g)), Int.add_left_neg, Int.zero_add]
  rw [@Int.sub_eq_add_neg 1 (g * g)]

theorem proj_minus_plus_prod (g : Int) : pMinus2 g * pPlus2 g = 1 - g * g := by
  rw [Int.mul_comm (pMinus2 g) (pPlus2 g)]
  exact proj_plus_minus_prod g

theorem proj_ortho_when_involution {g : Int} (hg : g * g = 1) :
    pPlus2 g * pMinus2 g = 0 := by
  rw [proj_plus_minus_prod g, hg, Int.sub_self]

theorem proj_plus_sq (g : Int) : pPlus2 g * pPlus2 g = 2 * pPlus2 g + (g * g - 1) := by
  unfold pPlus2
  rw [Int.add_mul 1 g (1 + g), @Int.mul_add 1 1 g, @Int.mul_add g 1 g]
  rw [Int.one_mul, Int.one_mul, Int.mul_one]
  rw [Int.two_mul (1 + g), @Int.sub_eq_add_neg (g * g) 1]
  rw [Int.add_assoc (1 + g) (1 + g) (g * g + -1)]
  rw [Int.add_assoc 1 g (g * g + -1), Int.add_comm 1 (g + (g * g + -1))]
  rw [<- Int.add_assoc g (g * g) (-1), Int.add_assoc (g + g * g) (-1) 1, Int.add_left_neg, Int.add_zero]

theorem proj_plus_idem {g : Int} (hg : g * g = 1) :
    pPlus2 g * pPlus2 g = 2 * pPlus2 g := by
  rw [proj_plus_sq g, hg, Int.sub_self, Int.add_zero]

theorem proj_minus_sq (g : Int) : pMinus2 g * pMinus2 g = 2 * pMinus2 g + (g * g - 1) := by
  unfold pMinus2
  rw [@Int.sub_eq_add_neg 1 g, Int.add_mul 1 (-g) (1 + -g), @Int.mul_add 1 1 (-g), @Int.mul_add (-g) 1 (-g)]
  rw [Int.one_mul, Int.one_mul, Int.neg_mul g 1, Int.mul_one, Int.neg_mul g (-g), Int.mul_neg g g, Int.neg_neg]
  rw [Int.two_mul (1 + -g), @Int.sub_eq_add_neg (g * g) 1]
  rw [Int.add_assoc (1 + -g) (1 + -g) (g * g + -1)]
  rw [Int.add_assoc 1 (-g) (g * g + -1), Int.add_comm 1 (-g + (g * g + -1))]
  rw [<- Int.add_assoc (-g) (g * g) (-1), Int.add_assoc (-g + g * g) (-1) 1, Int.add_left_neg, Int.add_zero]

theorem proj_minus_idem {g : Int} (hg : g * g = 1) :
    pMinus2 g * pMinus2 g = 2 * pMinus2 g := by
  rw [proj_minus_sq g, hg, Int.sub_self, Int.add_zero]

theorem proj_plus_at_one : pPlus2 1 = 2 := rfl

theorem proj_plus_at_neg_one : pPlus2 (-1) = 0 := rfl

theorem proj_minus_at_one : pMinus2 1 = 0 := rfl

theorem proj_minus_at_neg_one : pMinus2 (-1) = 2 := rfl

theorem proj_flip_sign (g : Int) : pPlus2 (-g) = pMinus2 g := by
  unfold pPlus2 pMinus2
  exact (@Int.sub_eq_add_neg 1 g).symm

theorem chiralVec_kills_minus {g eps : Int} (hg : g * g = 1) :
    pMinus2 g * chiralVec g eps = 0 := by
  unfold chiralVec
  change pMinus2 g * (pPlus2 g * eps) = 0
  rw [<- Int.mul_assoc (pMinus2 g) (pPlus2 g) eps, proj_minus_plus_prod g, hg, Int.sub_self, Int.zero_mul]

theorem chiralVec_nonneg_pos {g eps : Int} (hg : -1 <= g) (he : 0 <= eps) :
    0 <= chiralVec g eps := by
  unfold chiralVec
  have h1 : 0 <= 1 + g := by
    have ha := Int.add_le_add_left hg 1
    rw [Int.add_right_neg] at ha
    exact ha
  exact Int.mul_nonneg h1 he

theorem proj_nonneg_plus {g : Int} (hg : -1 <= g) : 0 <= pPlus2 g := by
  unfold pPlus2
  have ha := Int.add_le_add_left hg 1
  rw [Int.add_right_neg] at ha
  exact ha

theorem pPlus2_sample : pPlus2 1 = 2 := rfl

theorem pMinus2_sample : pMinus2 (-1) = 2 := rfl

theorem chiralVec_sample : chiralVec 1 5 = 10 := rfl

end SusyBoundaryChiralProjector
